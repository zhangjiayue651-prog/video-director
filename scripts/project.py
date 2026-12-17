"""Local project ledger. Python 3.9+, no external dependencies."""
import argparse
import json
import os
import sys
import tempfile
from decimal import Decimal
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def natural(n, label, floor=0):
    require(type(n) is int and n >= floor, f"{label} 应为不小于 {floor} 的整数")
    return n


def money(value):
    n = Decimal(str(value))
    require(n.is_finite() and n >= 0, "费用需为有限非负数")
    return n


def dependencies(items):
    seen, active = set(), set()

    def visit(key):
        require(key in items, f"缺少依赖 {key}")
        require(key not in active, f"循环依赖 {key}")
        if key in seen:
            return
        active.add(key)
        item = items[key]
        natural(item["version"], key, 1)
        require(item["status"] in ("待定", "待审", "已批准", "待复核"), f"{key} 状态无效")
        for parent in item["deps"]:
            visit(parent)
            if item["status"] == "已批准":
                require(items[parent]["status"] == "已批准", f"{key} 依赖未批准的 {parent}")
        active.remove(key)
        seen.add(key)

    for key in items:
        visit(key)


def revise(data, key):
    items = data["items"]
    dependencies(items)
    changed = {key}
    items[key]["version"] += 1
    items[key]["status"] = "待审"
    while True:
        more = {k for k, v in items.items() if changed.intersection(v["deps"])} - changed
        if not more:
            break
        for k in more:
            items[k]["status"] = "待复核"
        changed.update(more)
    print("已改版及关联复核", sorted(changed))


def check(data):
    items = data["items"]
    dependencies(items)
    fps = Fraction(str(data["fps"]))
    require(fps > 0, "帧率须为正")
    end = natural(data["frames"], "目标帧数", 1)
    limit = data.get("brief", {}).get("max_segment_seconds")
    if limit is None:
        print("模型时长上限待核实，不能据此提交生成")
    else:
        limit = Fraction(str(limit))
        require(limit > 0, "模型单段时长上限须为正")
    for name in ("shots", "segments"):
        cursor = 0
        ids = set()
        require(data[name], f"{name} 未填写")
        for key, start, stop in data[name]:
            require(key in items and key not in ids, f"未登记或重复编号 {key}")
            ids.add(key)
            natural(start, key)
            natural(stop, key)
            require(start == cursor and start < stop, f"{key} 空隙、重叠或区间无效，应从 {cursor} 开始")
            if name == "segments":
                if limit is not None:
                    require(stop-start <= limit*fps, f"{key} 超过 {limit} 秒")
                for shot, a, b in data["shots"]:
                    if a < stop and start < b:
                        require(shot in items[key]["deps"], f"{key} 未关联 {shot}")
            cursor = stop
        require(cursor == end, f"{name} 结束于 {cursor}，目标 {end}")
    print(f"两条时间线一致，{end} 帧，{float(end/fps):.4f} 秒")
    total = Decimal(0)
    unknown = not data["costs"]
    for label, count, retries, price in data["costs"]:
        tries = natural(count, label, 1) * (1 + natural(retries, label))
        if price is None:
            print(label, "单价待查")
            unknown = True
        else:
            total += tries * money(price)
    print("计划费用已知部分", total, data["unit"])
    if data["ceiling"] is not None:
        require(total <= money(data["ceiling"]), "超出预算")
    if unknown or data["ceiling"] is None:
        print("预算未核实")
    pending = [k for k, v in items.items() if v["status"] != "已批准"]
    print("未批准", pending, "。校验不提供执行授权。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["init", "check", "revise"])
    parser.add_argument("file", type=Path)
    parser.add_argument("id", nargs="?")
    args = parser.parse_args()
    path = args.file
    if args.action == "init":
        data = dict(name=path.parent.name, stage=1, fps=None, frames=None,
                    brief={}, items={}, shots=[], segments=[], costs=[],
                    unit="待定", ceiling=None, history=[])
        with path.open("x", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    if args.action == "check":
        check(data)
        return
    require(args.id in data["items"], "请给出已登记编号")
    data["history"].append(dict(revised=args.id, items=json.loads(json.dumps(data["items"]))))
    revise(data, args.id)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8", delete=False) as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    os.replace(f.name, path)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, OSError, ArithmeticError) as exc:
        sys.exit(f"无法完成：{exc}")

