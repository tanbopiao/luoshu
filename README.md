# 洛书 · 九宫之祖（luoshu）

[中文](README.md) | English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
太玄数理谱单算子仓：`luoshu` 及其全量用例。谱系见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义与工程映射

| 道统语义 | 工程映射 |
| --- | --- |
| 九宫纵横斜皆十五 | 幻方不变量：行/列/对角线和恒等，篡改即在校验时现形 |
| 洛出书，数之布局 | 布局分片：带权条目均衡分到 k 片（降序贪心入最轻片） |
| 总量守恒 | 分片前后下标无重无漏、载荷总和不变，守恒破坏即拒绝 |

## 这是什么

`luoshu` 把「守衡」范式做成两个最小可验证算子：

1. **幻方生成与校验**——经典三阶洛书 + 奇数阶 Siamese 法；`verify_magic()` 逐项核对元素集、行、列、对角线，任何一处被篡改都会在 detail 中现形。
2. **布局分片**——`distribute()` 把权重降序贪心入当前最轻片；`verify_conservation()` 复核总量守恒（下标并集恰为全集）。适合负载均衡、任务分片等「分而不丢」场景。

行为约定：负权重与 k<1 拒绝（`LuoshuError`）；非方阵、空阵判不通过；分片结果确定性（同输入同输出）。

## 快速开始

```bash
python3 luoshu_cli.py self   # 五项自检
python3 luoshu_cli.py demo   # 幻方 + 分片 + 篡改演示
python3 -m unittest discover -s . -p "test_*.py"   # 全量用例
python3 examples/demo.py     # 端到端演示
```

```python
from luoshu import luoshu_square, verify_magic, distribute, verify_conservation

ok, detail = verify_magic(luoshu_square())          # True, 幻和 15
shards = distribute([9, 7, 6, 5, 4, 3, 2], 3)       # 均衡三片
verify_conservation([9, 7, 6, 5, 4, 3, 2], shards)  # 总量守恒
```

## 六件套

- `luoshu.py` 核心算子（纯标准库，零依赖）
- `luoshu_cli.py` CLI（self / demo）
- `test_luoshu.py` 19 项单测（含篡改现形三例、守恒复核、边界拒绝）
- `examples/demo.py` 端到端演示
- `tests/regression.md` 回归沉淀
- `README.md` 本文档

## 保存价值与利用方案

- **保存价值**：洛书是「守衡不变量」最古老的可验证样本——纵横斜皆十五的约束使任何单点篡改必然全局现形，是校验器、账本完整性、分片守恒等工程范式的天然教材。
- **利用方案**：①幻方校验器可作 eval 基线的最小被测对象；②布局分片可直接服务任务调度与数据分片的均衡需求；③与 taiji（守衡序列）、hetu（图谱生成）构成数理谱三件套，共享守恒语义。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is luoshu?**
洛书 · 九宫之祖（luoshu） (luoshu) — luoshu 把「守衡」范式做成两个最小可验证算子：. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
