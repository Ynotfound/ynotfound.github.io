"""Run with Python 3 and SymPy, assertions enabled. No data or network needed."""
from sympy import symbols, Matrix, cancel, diff, Rational as R, factor

def zero(expr):
    assert cancel(expr)==0, factor(expr)

a,v,s,z,b,L,u,q,t,h,w=symbols("a v s z b L u q t h w")
g=Matrix([[1,1,1-a/2,1],[1,1,1,1-v/2],[1-a/2,1,1,1],[1,1-v/2,1,1]])
zero(16*g.det()-a*v*(a*v-4*(a+v)))
p=b*(1-b)
W=z*(1-z)
A=1-(1-2*z)*(1-2*b)
B2=16*W*p
zero(A**2-B2-4*(z-b)**2)
# Twice the Gram matrix, ordered q3, q4, r, k, ell.
g=Matrix([[0,s,s*b,s*z,s*z],[s,0,s*(1-b),s*(1-z),0],
          [s*b,s*(1-b),0,-u,2*L],[s*z,s*(1-z),-u,0,0],
          [s*z,0,2*L,0,2]])
f=cancel(g.det()/(2*s**3))
mu=(s*(z-b)-u)/4
var=(4+s*W)/(16*s*W)*(u**2+s*A*u+s**2*(z-b)**2)
zero(f+4*W*((L-mu)**2-var))
zero(f.subs(u,0)+4*W*L**2-2*s*W*(z-b)*L-s*(z-b)**2)
print("Two Gram determinants, angular sign square, heavy branch mean and variance OK")
G=w*(4-q*w)
F=(1-4*w)*G
for n in range(-5,8):
    zero(F*diff(w**n,w)+diff(F,w)*w**n/2-
         ((4*n+2)*w**n-(16+q)*(n+1)*w**(n+1)+q*(4*n+6)*w**(n+2)))
h=t*(1-t)
d=1-q*h*w
g=1-q*h+q*q*h*h*w
zero(G*diff(1/d,w)+diff(G,w)/(2*d)-diff((2*t-1)/d,t))
zero(((2*t-1)*diff(g,t)-G*diff(g,w))/(q*g*d)-(1-(4+q*w)*h)/g)
print("Cubic recurrence and box inhomogeneity OK")
def even(expr):
    return cancel((expr+expr.subs(z,1-z))/2)

def moments(expr):
    r=even(expr)
    a=cancel(r*W).subs(z,0)
    r=cancel(r-a/W)
    c=r.subs(z,0)
    e=cancel((r-c)/W)
    assert z not in e.free_symbols
    return c, cancel(e-s*a)

def project(Rz):
    r=cancel(Rz.subs(u,0))
    c=r.subs(z,b)
    H=cancel((r-c)/(z-b))
    Q=cancel((Rz-r)/u).as_poly(u)
    assert Q.degree()<=2
    T=Q.nth(0)-s*A*Q.nth(1)/2+s**2*(A**2+B2/2)*Q.nth(2)/4
    return Matrix([c,*moments(T-H/s),*moments(2*H/s)])

inputs=[u**3,u,0*u,(u-s*(z-b))**2,u-s*(z-b),4*(mu**2+var),1+0*u]
P=Matrix.hstack(*map(project,inputs))
h=2*b-1
expected=Matrix([[0,0,0,0,0,0,1],[s*s*(1-2*p)/2,1,0,s*(3*b-2),2,s*h/2,0],
                 [s*s*(6*p-1),0,0,0,0,-b*s,0],[0,0,0,-s*h,-2,-s*h/2,0],
                 [0,0,0,0,0,s*h,0]])
for e in P-expected: zero(e)
zero(P[:,[6,1,0,4,5]].det()-2*s**3*h*(1-6*p))
for e in P[:,3]-s*h*P[:,4]/2+s*(1-b)*P[:,1]: zero(e)
for e in h*P[2,:]+b*P[4,:]-Matrix([[s**2*h*(6*p-1),0,0,0,0,0,0]]):zero(e)
no=s*(z-b)+u
assert Matrix.hstack(*map(project,[1+0*u,u,W*u,no,W*no]))==Matrix.diag(1,1,1,2,2)
assert project((1-2*z)*no).is_zero_matrix
print("All 35 projection entries, exceptional minor, two kernels and test numerators OK")
pol=W*(4+s*W)
pb=pol.subs(z,b)
zero(pb+(diff(pb,b)+diff(pol,z))*(z-b)/2-pol-s*(p-W)*(z-b)**2)
for a,v in [(-q,q*b),(-q,q*(1-b)),(q*b,q*(1-b))]:
    A0=a+v-a*v/4
    B0=a*v
    kap=(diff(B0,b)/B0-diff(A0,b)/A0)/2
    l=R(1,4)-t*t
    D=A0+B0*t*t
    zero(sum(((2*kap*j*t*t+diff(j,b)*l)/D-
              (2*kap*(R(1,4)-1/j)+diff(j,b)/j**2))/(1-j*l) for j in (a,v)))
print("Moving-mark differential and all three Born decompositions OK")
