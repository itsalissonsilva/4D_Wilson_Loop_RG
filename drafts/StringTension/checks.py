"""Exact arithmetic checks for the string tension research blocks."""

from fractions import Fraction as F
from itertools import product


def defect_bound(w):
    return w**2 / (2 * (1 - w) ** 2)


def check_transfer():
    for spectrum in product(range(1, 5), repeat=4):
        total = sum(spectrum)
        p = [F(x, total) for x in spectrum]
        purity = sum(x*x for x in p)
        doubled = [x*x / purity for x in p]
        assert 1 - sum(x*x for x in doubled) <= defect_bound(1 - purity)
        for signs in product((1, -1), repeat=4):
            q = sum((w for w, s in zip(p, signs) if s < 0), F())
            assert 1 - sum(w*s for w, s in zip(p, signs)) == 2*q
            q2 = sum(w for w, s in zip(doubled, signs) if s < 0)
            assert q2 <= q*q / purity
    print("S03 and S07 passed for 4096 choices of weights and parity.")


def check_seed_and_margin():
    u = F(1, 48)
    x = F(1, 48)
    assert x / (1+x) == F(1, 49) < u
    c0 = F(1152, 25)
    assert defect_bound(8*u) == c0*u*u
    assert c0*u == F(24, 25)
    w = 4*u
    assert (1-w)**2 * (1-defect_bound(w)) == 1 - 2*w + w*w/2 >= F(5, 6)
    assert F(6, 5)*17**4*u**3 < 1 < F(6, 5)*18**4*u**3
    # Pick A = 18 and delay the charged recursion using the neutral bound.
    assert F(6, 5)*18**4*((c0*u)**16/c0)**3 < 1
    # Check the coefficients of each log cost after a variable number of steps.
    for n in range(1, 15):
        losses = [3 + j*j for j in range(n)]
        y = 31
        for loss in losses:
            y = 4*y - loss
        assert F(y, 4**n) == 31 - sum(F(v, 4**(i+1)) for i, v in enumerate(losses))
    print("S06 through S09 passed for the thresholds, delay and varying losses.")


def transverse(z0, z1, doubled0, doubled1):
    x = z0*z0 / doubled0 - 1
    xm = z1*z1 / doubled1 - 1
    z = z1 / z0
    q = (1-z)/2
    d = (xm-x)/(1+xm)
    q2 = (1-doubled1/doubled0)/2
    assert q2 == 2*q*(1-q) + z*z*d/2
    if d <= 4*q:
        assert q2 <= 4*q
    return q, q2


def check_failure():
    # Positive power sums from S08.md at lengths 1 and 2.
    eps, r = F(1, 100), F(1, 2)
    ordinary = [F(1), eps] + [eps*r*r]*4
    twisted = [F(1)] + [eps*r]*4
    q, q2 = transverse(sum(ordinary), sum(twisted),
                       sum(w*w for w in ordinary), sum(w*w for w in twisted))
    assert q == 0 and q2 > 0
    print("S08 reproduced the obstruction from positive transverse traces alone.")


def check_center_planes():
    # Independent periodic tx planes with Z2 plaquette weights 1 + t U_p.
    # The only closed subsets in each plane are empty and full.
    def partition(t, area, planes):
        v = t**area
        return (1+v)**planes, (1-v)**planes

    for t, area, planes in product([F(1, 4), F(2, 3), F(4, 5)], [4, 8, 12], [2, 4, 8]):
        z, zm = partition(t, area, planes)
        dz, dzm = partition(t, area, 2*planes)
        q, q2 = transverse(z, zm, dz, dzm)
        assert q2 == 2*q*(1-q)
        _, q4 = transverse(dz, dzm, *partition(t, area, 4*planes))
        assert q4 <= 4*q
        # Double t and x separately after widening.
        for n in [area, 2*area]:
            a, b = partition(t, n, 4*planes)
            c, d = partition(t, 2*n, 4*planes)
            assert (1-d/c)/2 <= ((1-b/a)/2)**2 * a*a/c
    print("S08 passed for 27 factorized center models. The Wilson bound remains open.")


if __name__ == "__main__":
    check_transfer()
    check_seed_and_margin()
    check_failure()
    check_center_planes()
