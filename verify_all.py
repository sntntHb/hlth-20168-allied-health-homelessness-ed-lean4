import random
from fractions import Fraction
rng = random.Random(20168)
for _ in range(5000):
    s = Fraction(rng.randint(10, 70), 100); ds = Fraction(rng.randint(1, 25), 100)
    l = Fraction(rng.randint(10, 70), 100); dl = Fraction(rng.randint(1, 25), 100)
    assert (s + ds) * (l + dl) - s * l == s * dl + l * ds + ds * dl > s * dl + l * ds
    N = Fraction(rng.randint(50, 500), 1); b1 = Fraction(rng.randint(5, 40), 100); b0 = b1 + Fraction(rng.randint(1, 40), 100)
    assert N * (1 - b1) - N * (1 - b0) == N * (b0 - b1) > 0
assert (Fraction(2, 5) + Fraction(3, 10)) * (Fraction(1, 2) + Fraction(1, 5)) - Fraction(2, 5) * Fraction(1, 2) == Fraction(29, 100)
print("HLTH-20168 VERIFY_ALL_PASS (5000 trials)")
