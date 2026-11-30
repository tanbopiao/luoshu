"""洛书单测：幻方不变量＋布局分片守恒＋篡改现形。仓内自洽，无外部依赖。"""

import unittest

from luoshu import (
    LuoshuError,
    distribute,
    luoshu_square,
    magic_constant,
    odd_magic_square,
    shard_loads,
    verify_conservation,
    verify_magic,
)


class MagicSquareTests(unittest.TestCase):
    def test_classic_luoshu_magic_15(self):
        ok, detail = verify_magic(luoshu_square())
        self.assertTrue(ok, detail)
        self.assertIn("15", detail)

    def test_odd_squares_3_5_7_9(self):
        for n in (3, 5, 7, 9):
            ok, detail = verify_magic(odd_magic_square(n))
            self.assertTrue(ok, f"n={n}: {detail}")

    def test_magic_constant_values(self):
        self.assertEqual(magic_constant(3), 15)
        self.assertEqual(magic_constant(5), 65)
        self.assertEqual(magic_constant(1), 1)

    def test_odd_rejects_even(self):
        with self.assertRaises(LuoshuError):
            odd_magic_square(4)

    def test_odd_rejects_small(self):
        with self.assertRaises(LuoshuError):
            odd_magic_square(1)

    def test_tamper_row_detected(self):
        bad = luoshu_square()
        bad[1][1] = 99
        ok, detail = verify_magic(bad)
        self.assertFalse(ok)
        self.assertIn("篡改现形", detail)

    def test_tamper_element_set_detected(self):
        bad = [[8, 1, 6], [3, 5, 7], [4, 9, 9]]
        ok, detail = verify_magic(bad)
        self.assertFalse(ok)
        self.assertIn("篡改现形", detail)

    def test_tamper_diagonal_detected(self):
        bad = luoshu_square()
        for row in bad:  # 整列交换：行列和仍守、对角线破
            row[0], row[1] = row[1], row[0]
        ok, detail = verify_magic(bad)
        self.assertFalse(ok)
        self.assertIn("对角线", detail)

    def test_non_square_rejected(self):
        ok, _ = verify_magic([[1, 2, 3]])
        self.assertFalse(ok)

    def test_empty_rejected(self):
        ok, _ = verify_magic([])
        self.assertFalse(ok)


class DistributeTests(unittest.TestCase):
    def test_conservation_holds(self):
        weights = [9, 7, 6, 5, 4, 3, 2]
        shards = distribute(weights, 3)
        ok, detail = verify_conservation(weights, shards)
        self.assertTrue(ok, detail)

    def test_loads_sum_equals_total(self):
        weights = [4, 7, 1, 9, 2, 6]
        shards = distribute(weights, 3)
        self.assertAlmostEqual(sum(shard_loads(weights, shards)), sum(weights))

    def test_balance_quality(self):
        weights = list(range(1, 11))
        shards = distribute(weights, 3)
        loads = shard_loads(weights, shards)
        self.assertLessEqual(max(loads) - min(loads), max(weights))

    def test_single_shard_takes_all(self):
        weights = [3, 1, 2]
        shards = distribute(weights, 1)
        self.assertEqual(sorted(shards[0]), [0, 1, 2])  # 降序贪心入片，序不保证原序

    def test_k_larger_than_items(self):
        shards = distribute([5, 2], 4)
        ok, _ = verify_conservation([5, 2], shards)
        self.assertTrue(ok)
        self.assertEqual(sum(1 for s in shards if s), 2)

    def test_negative_weight_rejected(self):
        with self.assertRaises(LuoshuError):
            distribute([1, -2], 2)

    def test_k_zero_rejected(self):
        with self.assertRaises(LuoshuError):
            distribute([1], 0)

    def test_empty_weights(self):
        shards = distribute([], 3)
        ok, _ = verify_conservation([], shards)
        self.assertTrue(ok)

    def test_deterministic(self):
        weights = [9, 7, 6, 5, 4, 3, 2]
        self.assertEqual(distribute(weights, 3), distribute(weights, 3))


if __name__ == "__main__":
    unittest.main()
