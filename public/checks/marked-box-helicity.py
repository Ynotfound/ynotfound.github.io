"""Rebuild the angular matrix from the displayed rational kernels.
Requires sympy. No numerical input or scalar integral evaluator is used."""
import sympy as sy
x,b,z=sy.symbols('x b z')
w=z*(1-z)
u=b*(1-b)
h=1-2*b
def reduce_moments(expr):
 even=sy.cancel((expr+expr.subs(z,1-z))/2)
 f=sy.cancel(even*w**2)
 coeff=[]
 for j in range(4):
  c=sy.cancel(f.subs(z,0))
  coeff.append(c)
  f=sy.cancel((f-c)/w)
 assert f==0
 a,b1,c,d=coeff
 return [sy.factor(c+x*a/3),sy.factor(d-x*b1+x*(x-16)*a/6)]
def row(v):
 p=lambda z:2*(-x*(1-z)-2)
 l=lambda z:sy.cancel((p(z)*((1-v)/(1-z))**2-p(v))/(v-z))
 r=lambda z:sy.cancel((p(z)*((1-z)/(1-v))**2-p(v))/(z-v))
 t=lambda z:p(z)*(1-v-z)**3/((1-v)**2*(1-z)**2)
 A=l(z)+r(1-z)+t(z)
 B=r(z)+r(1-z)+t(z)+t(1-z) if v==b else l(z)+l(1-z)
 return [p(v),*reduce_moments(A),*reduce_moments(B-A)]
D=sy.Matrix([[1,0,0,0,0],
 [0,0,0,h*(8*x-x*x+2*x*x*u),2*h*x*x],
 [1+x*u/2,-x/(4*u),x/(2*u),h*(x/2+x/(4*u)),-h*x/(2*u)],
 [0,x-4+2/u,x*h*h/u,-h*(x+2/u),-x*h*(1-2*u)/u],row(b),row(1-b)])
m=D.extract([2,3,4,5],[1,2,3,4])
# Only the first three Taylor coefficients enter the requested minor.
from itertools import permutations
coeff=0
for perm in permutations(range(4)):
 a,b1,c=1,0,0
 for i,j in enumerate(perm):
  p=sy.Poly(m[i,j],x)
  a,b1,c=a*p.nth(0),a*p.nth(1)+b1*p.nth(0),a*p.nth(2)+b1*p.nth(1)+c*p.nth(0)
 coeff+=(-1)**sum(v>t for i,v in enumerate(perm) for t in perm[i+1:])*c
print('Minor coefficient',sy.factor(coeff))
assert sy.cancel(coeff+64*h/(3*u**3))==0
right=D.subs(b,sy.Rational(1,2)).extract([2,3],[1,2])
print('Right angle determinant',sy.factor(right.det()))
assert sy.expand(right.det()+2*x*(x+4))==0
E=D.subs({b:sy.Rational(1,4),x:1})
v=sy.Matrix([(-1)**i*E.extract([j for j in range(6) if i!=j],range(5)).det() for i in range(6)])
assert E.rank()==5 and (v.T*E).is_zero_matrix
print('At b=1/4 and x=1, signed minors normalized by component 2',list(v/v[1]))

F=D.subs({x:1,b:sy.Rational(1,3)})
U=F.extract([2,3],[1,2])
r=F[4,:]-F.extract([4],[1,2])*U.inv()*F.extract([2,3],range(5))
assert r.extract([0],[1,2]).is_zero_matrix
d=sy.Matrix.vstack(F[0,:],F[1,:],r).extract(range(3),[0,3,4]).det()
print('Taylor-invisible rows at x=1,b=1/3',d)
assert d==-sy.Rational(398,81)
