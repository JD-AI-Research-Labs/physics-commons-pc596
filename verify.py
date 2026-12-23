"""Rational upper and lower bounds for the one-electron magnetic estimate."""
from fractions import Fraction as F
from math import isqrt


def root_bounds(x):
    scale = 10**12
    a = isqrt(x.numerator*scale**2//x.denominator)
    return F(a, scale), F(a+1, scale)


def up(x):
    return root_bounds(x)[1]


def down(x):
    return root_bounds(x)[0]


def atan_bounds(n):
    partial = sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(10))
    return partial, partial+F(1, 21*n**21)


def constants():
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    kl = 2/(hi/2+2/lo)
    ku = 2/(lo/2+2/hi)
    log2lo = 2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(9))
    assert kl/hi*(16*log2lo-11) > F('.026')
    assert ku*(4*(up(F(2))-1)-F(4, 15)*(down(F(2))+1)) < F('.92')
    # S_1^2 * S_(1/2)^2 = 2/(3 pi^2).
    assert F(2, 3)/lo**2 < F('.261')**2
    assert hi/8 < F('.627')**2
    assert F(137, 8)/hi > F('5.44')
    assert hi < F(16, 5)
    assert 137*kl**2-12*ku > 100
    assert F('1.19')**4 > 2 and F('1.28')**4 > 2*F('1.15')**2
    assert F('1.13')**2 < F('1.28') < F('1.132')**2
    print("Coulomb remainder > 0.026, mixed coefficient < 0.92")
    print("Sobolev product < 0.261, high-energy multiplier < 0.627")
    print("Field coefficient > 5.44, nuclear surplus coefficient > 100")


def slack(a, b):
    """For all normalized field strengths in [a,b], bound each cost upwards."""
    d = (1-a*a)/4
    u = F('.261')*b
    lo = F('.32')-F('.24')*b*b
    hi = F('.32')-F('.24')*a*a
    assert lo > 0 and lo <= hi
    v = u/2+up(hi+d+u*u/4)
    h = (u/2+up(hi+u*u/4))/down(lo)
    w = u*h+d/down(lo)
    P = v*v+w*w/4
    y = up(P)
    offset = F('1.28')*y+F('1.19')*up(d+u*u/F('.6'))
    cubic = up(v**3)
    linear = u+F('.92')*(F('.627')*w*F('1.132')+cubic/6)
    constant = 2*P+u*y+F('.92')*(F('.627')*w*offset/F('2.26')+3*cubic/2)
    maximum = constant+linear**2/(4*F('.026'))
    allowance = F('6.25')-F('.81')*b*b
    return allowance-maximum


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions (omit -O).")
    constants()
    n = 1024
    gap = min(slack(F(i, n), F(i+1, n)) for i in range(n))
    print(f"{n} closed cells, minimum slack > {(gap*1000000).__floor__()} millionths")
    assert gap > F(1, 5)
    print("PASS: scalar estimate for one electron and any finite number of nuclei")
