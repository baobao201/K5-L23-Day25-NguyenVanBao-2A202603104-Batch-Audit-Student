"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def _balanced_xy_offset(records):
    """Median (dx, dy) and sign-balanced offset across x>0/x<0 and y>0/y<0 halves."""
    dxs = [r[0] for r in records]
    dys = [r[1] for r in records]
    med_dx = statistics.median(dxs)
    med_dy = statistics.median(dys)
    x_pos = [r[0] for r in records if r[2] > 0]
    x_neg = [r[0] for r in records if r[2] < 0]
    y_pos = [r[1] for r in records if r[3] > 0]
    y_neg = [r[1] for r in records if r[3] < 0]
    bal_dx = 0.5 * (statistics.median(x_pos) + statistics.median(x_neg)) if len(x_pos) >= 5 and len(x_neg) >= 5 else med_dx
    bal_dy = 0.5 * (statistics.median(y_pos) + statistics.median(y_neg)) if len(y_pos) >= 5 and len(y_neg) >= 5 else med_dy
    return round(med_dx, 3), round(med_dy, 3), round(bal_dx, 3), round(bal_dy, 3), (len(x_pos) >= 5 and len(x_neg) >= 5)


def batch_rule_base(lot, ctx):
    """Check median box base per class against both ground_z and REF_BASE to avoid ramp false positives."""
    evidence, flag = {}, False
    flagged_classes = []
    for cls, ref in REF_BASE.items():
        grp = [b for b in lot if b["label"] == cls]
        if len(grp) < 5:
            continue
        key = cls.lower()
        med_base = round(statistics.median(base(b) for b in grp), 3)
        evidence[f"median_base_{key}"] = med_base
        evidence[f"n_{key}"] = len(grp)
        bgz = [base(b) - gz for b in grp if (gz := ctx.ground_z(b)) is not None]
        if len(bgz) >= 5:
            med_bgz = round(statistics.median(bgz), 3)
            e2_rate = round(sum(abs(v) > 0.3 for v in bgz) / len(bgz), 3)
            evidence[f"median_base_minus_ground_{key}"] = med_bgz
            evidence[f"n_ground_{key}"] = len(bgz)
            evidence[f"e2_rate_{key}"] = e2_rate
            if abs(med_bgz) > 0.35 and abs(med_base - ref) > 0.35:
                flag = True
                flagged_classes.append(cls)
                evidence[f"ref_{key}"] = ref
    if flagged_classes:
        evidence["flagged_classes"] = flagged_classes
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """Check per-class median dimensions, Table 4.3 pass rate, and E3 flag rate."""
    evidence, flag = {}, False
    flagged_classes = []
    for cls, bounds in SIZES.items():
        grp = [b for b in lot if b["label"] == cls]
        if len(grp) < 15:
            continue
        key = cls.lower()
        med_lwh = [round(statistics.median(b[k] for b in grp), 3) for k in "lwh"]
        in_43 = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", bounds)) for b in grp) / len(grp)
        e3_rate = sum(bool(rule_size(b, ctx)) for b in grp) / len(grp)
        out_dims = sum(not (lo <= m <= hi) for m, (lo, hi) in zip(med_lwh, bounds))
        evidence[f"median_lwh_{key}"] = med_lwh
        evidence[f"in_table_4_3_{key}"] = round(in_43, 3)
        evidence[f"e3_rate_{key}"] = round(e3_rate, 3)
        evidence[f"n_{key}"] = len(grp)
        if (out_dims >= 2 and in_43 < 0.25) or (e3_rate >= 0.30 and in_43 < 0.25):
            flag = True
            flagged_classes.append(cls)
    if flagged_classes:
        evidence["flagged_classes"] = flagged_classes
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Check horizontal XY offset between box centers and in-box LiDAR point medians."""
    evidence, flag = {}, False
    flagged_classes = []
    for cls in ("Car", "Cyclist", "Pedestrian"):
        grp = [b for b in lot if b["label"] == cls]
        if len(grp) < 5:
            continue
        key = cls.lower()
        records = []
        e6_count = 0
        for b in grp:
            pts = ctx.points_in(b)
            if len(pts) < 5:
                e6_count += 1
            else:
                records.append((
                    b["x"] - float(np.median(pts[:, 0])),
                    b["y"] - float(np.median(pts[:, 1])),
                    b["x"],
                    b["y"],
                ))
        evidence[f"e6_rate_{key}"] = round(e6_count / len(grp), 3)
        if len(records) < 5:
            continue
        med_dx, med_dy, bal_dx, bal_dy, has_both_x = _balanced_xy_offset(records)
        if cls == "Car":
            evidence["balanced_dxy_car"] = [bal_dx, bal_dy]
            evidence["n_pts_car"] = len(records)
            continue
        offset = round(math.hypot(med_dx, med_dy), 3)
        evidence[f"median_dxy_{key}"] = [med_dx, med_dy]
        evidence[f"offset_xy_{key}"] = offset
        evidence[f"n_pts_{key}"] = len(records)
        if len(records) >= 10 and offset > 0.20:
            if not has_both_x or math.hypot(bal_dx, bal_dy) > 0.18:
                flag = True
                flagged_classes.append(cls)
    if flagged_classes:
        evidence["flagged_classes"] = flagged_classes
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Check Cyclist orientation vs nearest Car within 8 m (requires camera confirmation)."""
    total_pairs = opposite = aligned = 0
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        deg = math.degrees(abs((b["yaw"] - nearest["yaw"] + math.pi) % math.tau - math.pi))
        total_pairs += 1
        if deg > 135:
            opposite += 1
        elif deg < 45:
            aligned += 1
    parallel = opposite + aligned
    opp_rate_all = round(opposite / total_pairs, 3) if total_pairs else 0.0
    opp_rate_parallel = round(opposite / parallel, 3) if parallel else 0.0
    flag = parallel >= 8 and opp_rate_parallel >= 0.60 and opp_rate_all >= 0.35
    evidence = {
        "cyclist_car_pairs_8m": total_pairs,
        "opposite_gt_135": opposite,
        "aligned_lt_45": aligned,
        "opp_rate_all": opp_rate_all,
        "opp_rate_parallel": opp_rate_parallel,
        "note": "Can mo anh camera >= 2 box Cyclist de xac nhan dau/duoi",
    }
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
