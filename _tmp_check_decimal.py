print(round(1.005, 2), round(0.15, 1), round(2.25, 1), round(0.35, 1), round(0.125, 2))
print(round(2.675, 2), (2.675).hex())
s = 0.0
for v in [0.1] * 10:
    s += v
print("naive", s, "sum", sum([0.1] * 10))
import math
print("fsum", math.fsum([0.1] * 10))
print("isclose", math.isclose(s, 1.0, rel_tol=1e-9))
from decimal import Decimal, getcontext, ROUND_HALF_UP, ROUND_HALF_EVEN
print("prec", getcontext().prec, getcontext().rounding)
getcontext().prec = 5
print("1/3 at prec5", Decimal(1) / Decimal(3))
getcontext().prec = 28
print("quantize", Decimal("1.005").quantize(Decimal("0.01")), Decimal("1.005").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
print("dec==float", Decimal("0.1") == 0.1, Decimal("0.5") == 0.5)
print("float->dec", Decimal(0.1))
print("format", format(Decimal("3.14159"), ".2f"))
from fractions import Fraction
print("frac", Fraction(0.1), Fraction("0.1"), Fraction(1, 3), float(Fraction(1, 3)))
print("round no ndigits type", type(round(2.5)), type(round(2.567, 2)))
print("repr dec", repr(Decimal("0.3")), str(Decimal("0.30")), Decimal("0.30") == Decimal("0.3"))
print("prec overflow", Decimal("1e40") + Decimal("1e40"))
print("int dec", Decimal(1) + Decimal(2))
try:
    Decimal("0.1") + 0.2
except TypeError as e:
    print("TypeError:", e)
