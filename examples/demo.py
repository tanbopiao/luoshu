"""端到端演示：洛书幻方 → 校验 → 布局分片 → 守恒 → 篡改现形。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from luoshu import (
    distribute,
    luoshu_square,
    odd_magic_square,
    shard_loads,
    verify_conservation,
    verify_magic,
)


def main() -> None:
    print("== 九宫之祖 ==")
    sq = luoshu_square()
    for row in sq:
        print("  " + " ".join(f"{v:2d}" for v in row))
    print("  ", verify_magic(sq)[1])

    print("== 五阶 Siamese ==")
    print("  ", verify_magic(odd_magic_square(5))[1])

    print("== 布局分片 ==")
    weights = [9, 7, 6, 5, 4, 3, 2]
    shards = distribute(weights, 3)
    for i, (shard, load) in enumerate(zip(shards, shard_loads(weights, shards)), 1):
        print(f"  片{i}: 条目{shard} 载荷{load:g}")
    print("  ", verify_conservation(weights, shards)[1])

    print("== 篡改现形 ==")
    bad = [row[:] for row in sq]
    bad[1][1] = 99
    print("  ", verify_magic(bad)[1])


if __name__ == "__main__":
    main()
