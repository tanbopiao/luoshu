# luoshu · Luoshu (The Lo Shu Square)

[中文](README.md) | English

Taixuan numerical spectrum · single-operator repository: `luoshu` and its full test suite. Lineage overview: [daotong-ops main repository](https://github.com/tanbopiao/daotong-ops).

**Lineage**: taixuan → taichu → taishi → taisu → taiyi → hunlun → yuanheng → qianyuan → kunyuan → taihe → taipu → wuji → taiji → liangyi → hetu → luoshu → xiantian
**Growth discipline**: follows the lineage rule "append-only, never overwrite"; the operator named by this repository is in the automated evolution loop.
**Wording**: "eternal autonomy" is stated faithfully as *sustainable and pausable*.

## Name semantics and engineering mapping

| Classical semantics | Engineering mapping |
| --- | --- |
| All rows, columns and diagonals of the 3×3 square sum to fifteen | Magic-square invariant: row/column/diagonal sums are constant, so any tampering surfaces at verification time |
| "The Lo river brought forth the scroll" — the layout of numbers | Layout partitioning: weighted entries are balanced across k shards (descending greedy into the lightest shard) |
| Conservation of totals | Shard before/after index sets match exactly with no gaps or overlaps, and total payload is unchanged; a conservation break is rejected |

## What is this

`luoshu` turns the "invariant conservation" paradigm into two minimal verifiable operators:

1. **Magic-square generation and verification** — the classic 3×3 Lo Shu square plus the Siamese method for odd orders; `verify_magic()` checks the element set, every row, column and diagonal, so any tampering surfaces in the detail output.
2. **Layout partitioning** — `distribute()` greedily assigns weights in descending order to the currently lightest shard; `verify_conservation()` re-checks conservation of totals (the index union is exactly the full set). Suited to load balancing, task sharding and other "split without losing" scenarios.

Behavior contract: negative weights and k < 1 are rejected (`LuoshuError`); non-square or empty matrices fail verification; partitioning is deterministic (same input, same output).

## Quick start

```bash
python3 luoshu_cli.py self   # five self-checks
python3 luoshu_cli.py demo   # magic square + partitioning + tamper demo
python3 -m unittest discover -s . -p "test_*.py"   # full test suite
python3 examples/demo.py     # end-to-end demo
```

```python
from luoshu import luoshu_square, verify_magic, distribute, verify_conservation

ok, detail = verify_magic(luoshu_square())          # True, magic sum 15
shards = distribute([9, 7, 6, 5, 4, 3, 2], 3)       # balanced three shards
verify_conservation([9, 7, 6, 5, 4, 3, 2], shards)  # totals conserved
```

## The six pieces

- `luoshu.py` — core operator (pure standard library, zero dependencies)
- `luoshu_cli.py` — CLI (self / demo)
- `test_luoshu.py` — 19 unit tests (including three tamper-surfacing cases, conservation re-checks, boundary rejections)
- `examples/demo.py` — end-to-end demo
- `tests/regression.md` — regression notes
- `README.md` — this document

## Preserved value and usage plan

- **Preserved value**: the Lo Shu square is one of the oldest verifiable samples of an "invariant conservation" pattern — the all-fifteen constraint makes any single-point tampering necessarily surface globally, a natural textbook case for verifiers, ledger integrity and shard conservation.
- **Usage plan**: ① the magic-square verifier serves as a minimal test target for eval baselines; ② layout partitioning directly serves balancing needs in task scheduling and data sharding; ③ together with taiji (conservation sequences) and hetu (graph generation) it forms the numerical-spectrum trio, sharing conservation semantics.

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">Huodou Cloud AIOS · Official site</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope profile</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">More works · Portal navigation</a>
</p>

<p align="center"><sub>Portal links auto-appended · append-only, never overwrite · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->
