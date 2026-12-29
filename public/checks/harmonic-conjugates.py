"""Circle periods and the real cutoff integral. Standard library only."""
from math import atan, cos, sin, pi, isclose, fsum

def period(c, r, sign, poles, n=4096):
    def sample(j):
        t = sign*2*pi*j/n
        z = r*complex(cos(t), sin(t))
        dz = 1j*z*sign
        return sum(w*(dz/(c+z-a)).imag for a,w in poles)
    return fsum(map(sample, range(n)))/n  # units of 2 pi

for sign in (1,-1):
    for c,r,answer in ((0,.25,1),(1,.25,-1),(0,2,0)):
        v=period(c,r,sign,[(0,1),(1,-1)])
        assert abs(v-answer*sign)<1e-11
        print("center, radius, turns, period / (2pi)", c,r,sign,v)
for b in (.5,1.,2.):
    for R in (b,4*b,16*b):
        n=16384
        h=2*R/n
        def f(i):return 1/((i*h-R)**2+b*b)
        S=h/3*fsum(f(i)*(1 if i in (0,n) else 4 if i%2 else 2) for i in range(n+1))
        exact=2*atan(R/b)/b
        assert isclose(S,exact,rel_tol=1e-12)
        assert 0 < pi/b-exact < 2/R
        print("b, cutoff, integral, omitted tail", b,R,S,pi/b-S)
