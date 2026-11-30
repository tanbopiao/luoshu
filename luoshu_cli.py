#!/usr/bin/env python3
"""洛书 CLI：self 自检 / demo 演示，零依赖。"""

import argparse
import sys

import luoshu


def cmd_self() -> int:
    checks = [
        ("经典洛书幻和 15", _check(lambda: luoshu.magic_constant(3) == 15 and luoshu.verify_magic(luoshu.luoshu_square())[0])),
        ("奇数阶 3/5/7 全过校验", _check(lambda: all(luoshu.verify_magic(luoshu.luoshu_square() if n == 3 else luoshu.odd_magic_square(n))[0] for n in (3, 5, 7)))),
        ("篡改现形", _check(lambda: not luoshu.verify_magic([[8, 1, 6], [3, 5, 99], [4, 9, 2]])[0])),
        ("分片总量守恒", _check(lambda: luoshu.verify_conservation([4, 7, 1, 9, 2, 6], luoshu.distribute([4, 7, 1, 9, 2, 6], 3))[0])),
        ("负权重拒绝", _check(lambda: _raises(lambda: luoshu.distribute([1, -2], 2)))),
    ]
    ok = True
    for name, passed in checks:
        print(f"  {'PASS' if passed else 'FAIL'}  {name}")
        ok = ok and passed
    print(f"自检: {'全绿' if ok else '未通过'}")
    return 0 if ok else 1


def cmd_demo() -> int:
    sq = luoshu.luoshu_square()
    print("经典洛书（三阶）：")
    for row in sq:
        print("  " + " ".join(f"{v:2d}" for v in row))
    print("  校验:", luoshu.verify_magic(sq)[1])

    sq5 = luoshu.odd_magic_square(5)
    print("\n五阶 Siamese 幻方：")
    for row in sq5:
        print("  " + " ".join(f"{v:2d}" for v in row))
    print("  校验:", luoshu.verify_magic(sq5)[1])

    weights = [9, 7, 6, 5, 4, 3, 2]
    shards = luoshu.distribute(weights, 3)
    loads = luoshu.shard_loads(weights, shards)
    print("\n布局分片（权重", weights, "→ 3 片）：")
    for s, (shard, load) in enumerate(zip(shards, loads), 1):
        print(f"  片{s}: 条目{shard} 载荷{load:g}")
    print("  守恒:", luoshu.verify_conservation(weights, shards)[1])

    bad = [row[:] for row in sq]
    bad[0][0] = 99
    ok, detail = luoshu.verify_magic(bad)
    print("\n篡改演示（左上角改 99）:", detail if not ok else "未现形（异常）")
    return 0


def _check(fn) -> bool:
    try:
        return bool(fn())
    except Exception:
        return False


def _raises(fn) -> bool:
    try:
        fn()
        return False
    except luoshu.LuoshuError:
        return True


def main() -> int:
    parser = argparse.ArgumentParser(description="洛书 · 幻方不变量与布局分片")
    parser.add_argument("command", choices=["self", "demo"])
    args = parser.parse_args()
    return {"self": cmd_self, "demo": cmd_demo}[args.command]()


if __name__ == "__main__":
    sys.exit(main())
