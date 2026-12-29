"""Phase volume for labeled final states. No imports beyond the standard library."""
from math import sqrt, pi, cos, sin, comb, fsum

def integrate(f,n=8192):
    # Midpoint rule on [0, pi/2].
    h=pi/(2*n)
    return h*fsum(f((j+.5)*h) for j in range(n))

def volume(E,x,y,z):
    assert min(x,y,z)>0 and E>x+y+z
    a,b,c,d=(x-y)**2,(x+y)**2,(E-z)**2,(E+z)**2
    def f(phi):
        u,v=sin(phi),cos(phi)
        t=b+(c-b)*u*u
        return 2*(c-b)**2*(u*v)**2*sqrt((t-a)*(d-t))/t
    return integrate(f)/(128*pi**3*E**2)

for k in (.25,.5,.75):
    integral=2*integrate(lambda x:1/sqrt(1-k*k*sin(x)**2))/pi
    series=fsum((comb(2*n,n)/4**n)**2*k**(2*n) for n in range(90))
    assert abs(integral-series)<1e-12
    print("modulus, T/T0", k,integral)
m=(1.,1.5,2.)
v=[volume(6.,*(m[i:]+m[:i])) for i in range(3)]
assert max(v)-min(v)<1e-12*max(v)
print("spectator choices",v)
errors=[]
for q in (.1,.01,.001,.0001):
    ratio=volume(3+q,1,1,1)*192*sqrt(3)*pi**2/q**2
    errors.append(abs(ratio-1))
    print("kinetic energy, ratio to leading term",q,ratio)
assert all(a>b for a,b in zip(errors,errors[1:])) and errors[-1]<1e-4
