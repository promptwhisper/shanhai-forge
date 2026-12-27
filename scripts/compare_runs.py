"""Find the first changed simulation state in two tick-ordered JSONL traces."""
import argparse
from decimal import Decimal
from itertools import zip_longest
import json
import sys


def finite_number(value):
    number = Decimal(value)
    if not number.is_finite():
        raise ValueError(f"非有限数字 {value}")
    return number


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"重复字段 {key!r}")
        result[key] = value
    return result


def rows(filename):
    previous = None
    with open(filename, encoding="utf-8-sig") as file:
        for index, line in enumerate(file, 1):
            if not line.strip():
                continue
            try:
                entry = json.loads(line, parse_float=finite_number,
                                   parse_constant=finite_number,
                                   object_pairs_hook=unique_object)
                if not isinstance(entry, dict):
                    raise ValueError("每行须是对象")
                tick, state = entry.get("tick"), entry.get("state")
                if type(tick) is not int or (previous is not None and tick <= previous):
                    raise ValueError("tick 须是严格递增的整数")
                if not isinstance(state, dict) or not state:
                    raise ValueError("state 须是非空对象")
            except ValueError as exc:
                raise ValueError(f"{filename} 第 {index} 行，{exc}") from exc
            previous = tick
            yield tick, state
    if previous is None:
        raise ValueError(f"{filename} 没有记录")


def difference(a, b, epsilon, path="state"):
    if type(a) in (int, Decimal) and type(b) in (int, Decimal):
        if abs(Decimal(a) - Decimal(b)) <= epsilon:
            return None
    elif type(a) is type(b):
        if isinstance(a, dict):
            for key in sorted(a.keys() | b.keys()):
                if key not in a or key not in b:
                    return f"{path}.{key} 在{'旧版' if key not in a else '新版'}缺失"
                changed = difference(a[key], b[key], epsilon, f"{path}.{key}")
                if changed:
                    return changed
            return None
        if isinstance(a, list):
            if len(a) != len(b):
                return f"{path} 长度 {len(a)} → {len(b)}"
            for index, (left, right) in enumerate(zip(a, b)):
                changed = difference(left, right, epsilon, f"{path}[{index}]")
                if changed:
                    return changed
            return None
        if a == b:
            return None
    return f"{path} {a!r} → {b!r}"


def compare(before, after, epsilon):
    count = 0
    first = None
    for a, b in zip_longest(rows(before), rows(after)):
        count += 1
        # Continue parsing after a change to catch truncated or invalid logs.
        if first:
            continue
        if a is None or b is None:
            first = f"{'旧版' if a is None else '新版'}提前结束，另一份到达 tick {(a or b)[0]}"
        elif a[0] != b[0]:
            first = f"第 {count} 条 tick {a[0]} → {b[0]}"
        else:
            change = difference(a[1], b[1], epsilon)
            if change:
                first = f"tick {a[0]}，{change}"
    print(f"首次差异在 {first}" if first else f"{count} 条状态一致")
    return int(first is not None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--epsilon", default="0", help="数值绝对误差上限")
    args = parser.parse_args()
    try:
        epsilon = finite_number(args.epsilon)
        if epsilon < 0:
            raise ValueError("误差上限不能为负")
        return compare(args.before, args.after, epsilon)
    except (OSError, ValueError, ArithmeticError) as exc:
        print(f"输入无效，{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
