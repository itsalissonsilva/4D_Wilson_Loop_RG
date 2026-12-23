"""Check the seam response on two interacting 2 x 2 x 2 Z2 tori."""

from math import exp, isclose, log


# Each vertex has outgoing time and x links. Parallel edges are distinct.
EDGES = [(v, v ^ step) for v in range(4) for step in (2, 1)]
TREE = {0, 1, 2}
STATES = [sum(((v >> j) & 1) << k
              for j, k in enumerate(sorted(set(range(8)) - TREE)))
          for v in range(32)]
GAUGES = [sum((((h >> a) ^ (h >> b)) & 1) << k
              for k, (a, b) in enumerate(EDGES)) for h in range(16)]


def layer_energy(u, twist):
    total = 0
    for v in range(4):
        face = (2*v, 2*(v ^ 2)+1, 2*(v ^ 1), 2*v+1)
        odd = sum((u >> k) & 1 for k in face) % 2
        total += (-1 if odd else 1) * (-1 if twist and v == 0 else 1)
    return total


def kernel(c):
    # Sum over the four y links joining adjacent tx layers.
    val, deriv = [], []
    for u in STATES:
        scores = [8-2*(u ^ h).bit_count() for h in GAUGES]
        weights = [exp(c*x)/16 for x in scores]
        val.append(sum(weights))
        deriv.append(sum(x*w for x, w in zip(scores, weights)))
    return val, deriv


def matrix(f):
    return [[f(i, j) for j in range(32)] for i in range(32)]


def multiply(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def trace_product(a, b):
    return sum(x*y for row, col in zip(a, zip(*b)) for x, y in zip(row, col))


def periodic(beta, twist):
    # One full y transfer, evaluated for periods two and four.
    k, _ = kernel(beta)
    d = [exp(beta*layer_energy(u, twist)) for u in STATES]
    t = matrix(lambda i, j: d[i]*k[i ^ j])
    t2 = multiply(t, t)
    return trace_product(t, t), trace_product(t2, t2)


def seam(beta, s, twist, interior):
    # Two internal edges, two direct closures and two crossed closures.
    direct, dp = kernel(beta*(1-s))
    cross, cp = kernel(beta*s)
    d = [exp(beta*layer_energy(u, twist)) for u in STATES]
    f = matrix(lambda i, j: d[i]*interior[i ^ j]*direct[i ^ j]*d[j])
    df = matrix(lambda i, j: -beta*d[i]*interior[i ^ j]*dp[i ^ j]*d[j])
    g = matrix(lambda i, j: cross[i ^ j])
    dg = matrix(lambda i, j: beta*cp[i ^ j])
    fg = multiply(f, g)
    z = trace_product(fg, fg)
    dz = 2*(trace_product(fg, multiply(df, g)) + trace_product(fg, multiply(f, dg)))
    return z, dz/z


def check(beta, steps=32):
    plain, tw = periodic(beta, False), periodic(beta, True)
    q, wide = [(1-b/a)/2 for a, b in zip(plain, tw)]
    interior, _ = kernel(beta)
    acc = 0
    for i in range(steps+1):
        s = i/steps
        a, da = seam(beta, s, False, interior)
        b, db = seam(beta, s, True, interior)
        z = b/a
        assert 0 < z < 1
        if i == 0:
            assert isclose(a, plain[0]**2, rel_tol=1e-12)
            assert isclose(b, tw[0]**2, rel_tol=1e-12)
            assert isclose((1-z)/2, 2*q*(1-q), rel_tol=1e-11)
        if i == steps:
            assert isclose(a, plain[1], rel_tol=1e-12)
            assert isclose(b, tw[1], rel_tol=1e-12)
        weight = 1 if i in (0, steps) else (4 if i % 2 else 2)
        acc += weight * z/(1-z)*(da-db)
    integral = acc/(3*steps)
    error = abs(integral-log(wide/(2*q*(1-q))))
    print(f"beta={beta:.2f}  q={q:.8f}  ratio={wide/q:.8f}  I={integral:.8f}  error={error:.2g}")
    assert error < 1e-6
    return integral


if __name__ == "__main__":
    values = [check(coupling) for coupling in (0.28, 0.46, 0.63, 0.80)]
    assert min(values) < 0 < max(values)
