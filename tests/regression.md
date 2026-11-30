# 回归沉淀（tests/regression.md）

## R1 幻方不变量回归（2026-11-30）

- 场景：verify_magic 对元素集、行、列、对角线四层逐一核对，任何一层被篡改必须现形。
- 用例：`test_tamper_row_detected`（行和失守）、`test_tamper_element_set_detected`（元素集失守）、`test_tamper_diagonal_detected`（对角线失守）。
- 断言：ok=False 且 detail 含「篡改现形」。
- 状态：3/3 绿。

## R2 布局分片守恒回归（2026-11-30）

- 场景：distribute 分片后 verify_conservation 必须确认下标无重无漏、载荷总和不变。
- 用例：`test_conservation_holds`、`test_loads_sum_equals_total`、`test_k_larger_than_items`（k>条目数时空片合法）。
- 断言：守恒成立，总和相等。
- 状态：3/3 绿。

## R3 边界拒绝回归（2026-11-30）

- 场景：负权重、k<1、偶数阶、n<3、非方阵、空阵均须拒绝或判不通过，不静默吞掉。
- 用例：`test_negative_weight_rejected`、`test_k_zero_rejected`、`test_odd_rejects_even`、`test_odd_rejects_small`、`test_non_square_rejected`、`test_empty_rejected`。
- 状态：6/6 绿。
