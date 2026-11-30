"""洛书 · 九宫之祖（luoshu）

道统出处：洛出书，九宫纵横斜皆十五。
工程映射：
  1) 幻方生成与校验——九宫不变量（行/列/对角线和恒等）作为「守衡」范式
     的最小可验证样本，任何一处被篡改都会在校验时现形；
  2) 布局分片——把一组带权条目均衡分到 k 片，贪心入最轻片，
     分片前后总量守恒（sum 不多不少），守恒破坏即拒绝。

纯标准库，零依赖。
"""

from __future__ import annotations

__version__ = "0.1.0"


class LuoshuError(ValueError):
    """洛书算子入参或不变量违规。"""


# --------------------------------------------------------------- 幻方生成

def luoshu_square() -> list[list[int]]:
    """经典洛书三阶幻方：纵横斜皆 15。"""
    return [[8, 1, 6], [3, 5, 7], [4, 9, 2]]


def odd_magic_square(n: int) -> list[list[int]]:
    """奇数阶幻方（Siamese/缅甸法），n 为奇数且 >= 3。"""
    if n < 3 or n % 2 == 0:
        raise LuoshuError(f"奇数阶幻方要求 n 为奇数且 >= 3，收到 n={n}")
    grid = [[0] * n for _ in range(n)]
    r, c, v = 0, n // 2, 1
    for _ in range(n * n):
        grid[r][c] = v
        v += 1
        nr, nc = (r - 1) % n, (c + 1) % n
        if grid[nr][nc]:
            r = (r + 1) % n
        else:
            r, c = nr, nc
    return grid


# --------------------------------------------------------------- 幻方校验

def magic_constant(n: int) -> int:
    """n 阶幻方由 1..n^2 构成时的幻和。"""
    if n < 1:
        raise LuoshuError(f"阶数须为正，收到 n={n}")
    return n * (n * n + 1) // 2


def verify_magic(square: list[list[int]]) -> tuple[bool, str]:
    """校验幻方不变量：方阵、行列对角线幻和一致且等于理论幻和。

    返回 (ok, detail)；被篡改的方阵在此现形。
    """
    n = len(square)
    if n == 0 or any(len(row) != n for row in square):
        return False, "非方阵"
    want = magic_constant(n)
    expect = set(range(1, n * n + 1))
    flat = [v for row in square for v in row]
    if sorted(flat) != sorted(expect):
        return False, f"元素集非 1..{n * n}，篡改现形"
    for i, row in enumerate(square):
        if sum(row) != want:
            return False, f"第 {i} 行和 {sum(row)} != 幻和 {want}，篡改现形"
    for j in range(n):
        col = sum(square[i][j] for i in range(n))
        if col != want:
            return False, f"第 {j} 列和 {col} != 幻和 {want}，篡改现形"
    diag = sum(square[i][i] for i in range(n))
    anti = sum(square[i][n - 1 - i] for i in range(n))
    if diag != want or anti != want:
        return False, f"对角线和 ({diag},{anti}) != 幻和 {want}，篡改现形"
    return True, f"不变量成立：{n} 阶幻和 {want}"


# --------------------------------------------------------------- 布局分片

def distribute(weights: list[int | float], k: int) -> list[list[int]]:
    """把带权条目均衡分到 k 片：降序贪心入当前最轻片。

    返回长度 k 的下标分片；总量守恒由 verify_conservation 复核。
    """
    if k < 1:
        raise LuoshuError(f"分片数须 >= 1，收到 k={k}")
    if any(w < 0 for w in weights):
        raise LuoshuError("权重须非负（负权重破坏均衡语义）")
    loads = [0.0] * k
    shards: list[list[int]] = [[] for _ in range(k)]
    for i in sorted(range(len(weights)), key=lambda j: weights[j], reverse=True):
        t = min(range(k), key=lambda s: (loads[s], s))
        shards[t].append(i)
        loads[t] += weights[i]
    return shards


def shard_loads(weights: list[int | float], shards: list[list[int]]) -> list[float]:
    return [sum(weights[i] for i in shard) for shard in shards]


def verify_conservation(
    weights: list[int | float], shards: list[list[int]]
) -> tuple[bool, str]:
    """总量守恒校验：分片并集恰为全部下标、无重无漏。"""
    n = len(weights)
    seen: list[int] = []
    for shard in shards:
        seen.extend(shard)
    if sorted(seen) != list(range(n)):
        return False, f"下标并集失守（重/漏），守恒破坏：{sorted(seen)} != 0..{n - 1}"
    return True, f"总量守恒成立：{n} 条全部分片无重无漏"
