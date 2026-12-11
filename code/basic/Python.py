import sys
# Py3.11+: int <-> str raises ValueError above 4300 digits by default
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
# 10^5 位數減去 100 位數的數字：Python int 是 immutable，
# 所以會把 10^5 位整個掃過並複製一次，是 O(10^5)，
# 不是 O(100)（不過內部是用 2^30 進位存，
# 10^5 位只有約 1.1×10^4 個 limb），
# 如果要多次減小數字的話，先把要減的數 sum 起來，
# 再與大數相減。
input = sys.stdin.readline
readStr  = lambda: input().rstrip('\r\n')
readInt  = lambda: int(input())
readInts = lambda: list(map(int, input().split()))
from decimal import *
getcontext().prec = 100  # total sig. digits (int + frac part)
x = Decimal(str(x))
y = Decimal("6.7")
x *= y
print(x.quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN))
# ROUND_CEILING  : To INF           (2.9 -> 3, -2.1 -> -2)
# ROUND_FLOOR    : To -INF          (2.1 -> 2, -2.9 -> -3)
# ROUND_HALF_EVEN: To nearest even  (2.5 -> 2,  3.5 -> 4)
# ROUND_HALF_UP  : Half away from 0 (2.5 -> 3, -2.5 -> -3)
# ROUND_HALF_DOWN: Half towards 0   (2.5 -> 2, -2.5 -> -2)
# ROUND_UP       : Away from 0      (2.1 -> 3, -2.1 -> -3)
# ROUND_DOWN     : Truncate to 0    (2.9 -> 2, -2.9 -> -2)
# <Default>: ROUND_HALF_EVEN
# <Standard School Math>: ROUND_HALF_UP
