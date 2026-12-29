"""Selected checks on the printed identities. Python 3, numpy, scipy, sympy.
No network or data files. Run without Python's -O flag."""
from itertools import combinations,permutations
from collections import Counter
import sympy as sy
import scipy.special as sp
import scipy.integrate as si
import numpy as np
from numpy.polynomial.legendre import leggauss

A,B,s,t=4,1,-7,16
u,d=-s-t,A-B
D=sy.Matrix([[0,0,0,1,B,0,B**2-s*d,-u*d],
             [0,0,0,0,s,u,s*(2*B+s),u*(B+s)],
             [1,B-t,(B-t)**2,0,0,0,0,0],
             [1,B+sy.Rational(s,2),B**2+sy.Rational(s*(2*B+s),2),0,0,0,0,-sy.Rational(s*u,2)]])
assert D.rank()==4 and D*sy.Matrix([945,63,0,-675,0,150,0,25])==sy.zeros(4,1)
minimal=[]
for n in range(1,6):
 for sub in combinations(range(8),n):
  if not any(i.issubset(sub) for i in minimal) and D[:,sub].rank()<n:
   minimal.append(set(sub))
print('Minimal supports by size',dict(Counter(map(len,minimal))))
assert Counter(map(len,minimal))=={3:5,5:18}

def cube(n):
 x,w=leggauss(n)
 x=(1+x)/2
 w=w/2
 c=x[:,None,None]
 a=(1-c)*x[None,:,None]
 b=1-a-c
 r=1-x
 f=(1-c)*r/((1+a*c*r*r+b*x*r)*(1+a*c*r))
 return -np.sqrt(8)*np.einsum('i,j,k,ijk',w,w,w,f)
def reduced(c):
 r1=1j*np.sqrt(c*(1-c))
 r2=np.sqrt((1-c)*(5-c))
 beta=-1-c-c*(1-c)
 z=beta/(1+c)
 rho=np.array([-1+r1,-1-r1,-1,-1-c*(1-c),-1-(1-c)/2+r2/2,-1-(1-c)/2-r2/2])
 # scipy.special.spence(x) = Li_2(1-x)
 return np.dot([1,1,1,-1,-1,-1],sp.spence(z/rho)).real*np.sqrt(8)/beta
h0,h1=cube(24),cube(48)
h2,err=si.quad(reduced,0,1,epsabs=2e-13,epsrel=2e-13)
print('H(-1,-1) cube 24, cube 48, dilogarithms',h0,h1,h2,'quadrature estimate',err)
assert max(abs(h0-h1),abs(h1-h2),abs(h1+.6131998663589796))<1e-11
z,t,y=sy.symbols('z t y')
S,T,U=map(sy.Rational,(1,'-1/4','-3/4'))
amp=lambda x,j,k:8*x*(2*x+(x-4)*j**2)/(j*(x*j+4*k))
assert (amp(S,T,U),amp(S,U,T))==(sy.Rational(232,13),sy.Rational(40,21))
print('Five-line weights',amp(S,T,U),amp(S,U,T))
assert sy.integrate(z*(1-z)/4,(z,0,1))==sy.Rational(1,24)
print('Active ordered real pairings',sum(2 for p in permutations('abcK') if set(p[:2]) in ({'a','b'},{'c','K'})))
assert sum(2 for p in permutations('abcK') if set(p[:2]) in ({'a','b'},{'c','K'}))==16
m=sy.Matrix([[946,327,0,427,974],[800,588,786,864,102],[59,665,906,781,323],
             [409,190,849,696,664],[525,724,41,659,394]])
print('Determinant of transcribed rows mod 1009',m.det()%1009)
assert m.det()%1009==257
b=sy.Rational(3,2)
F=(z*z-1)*(z-b)*(z-sy.Rational(11,6))
B=(t-4)*(7*t-20)
K=96*B
D=t*(3*t-10)*(2*t*t-9*t+8)
L=32*t*(3*t-10)*(7*t-24)*z*z-16*t*(3*t-10)*(7*t*t-80)*z+625*t**4-4512*t**3+9824*t**2-7680*t+6400
assert sy.expand(sy.discriminant(L,z)-384*B**2*D)==0
assert sy.expand(L.subs(z,t/2)-B**2)==0
T=16*(-336*t*t*z+625*t*t+336*t*z*z+560*t*z-2256*t-560*z*z+2160)
assert sy.expand(L.diff(t)**2-K**2*F-L*T)==0
R=-t/2-8/(7*(7*t-24))
assert sy.cancel(R.diff(t)+7*B/(2*(7*t-24)**2))==0
X=3-15/(z-b)
Y=-90*y/(z-b)**2
assert sy.cancel((Y**2).subs(y**2,F)-(X-9)*(X-33)*(X+42))==0
def curve_diff(f):
 return f.diff(z)+f.diff(y)*F.diff(z)/(2*y)
val=0
for u in (3*X-99,15*X-135):
 val+=4*(Y*curve_diff(u)-u*curve_diff(Y))/(Y**2-u**2)
target=4*(7*z**3-36*z**2+60*z-33)/((z-2)*(7*z-10))
num=sy.fraction(sy.cancel(val*y-target))[0]
assert sy.rem(num,y*y-F,y)==0
print('Pole cover, cubic and logarithmic derivative verified')
eps=sy.symbols('eps')
r=1/((2*eps-1)*(1-eps)*eps**2)
assert sy.cancel(r+1/(eps**2*(1-eps)*(1-2*eps)))==0
print('Vacuum example rational factor',sy.series(r,eps,0,2))

# Sunrise recurrence at positive masses on the physical interval.
s=49
Q=(z**2-10*z+9)*(z**2-2*(s+9)*z+(s-9)**2)
assert sy.Poly(z*Q.diff(z),z).LC()==4
def J(n):
 def f(x):
  v=9+7*np.sin(x)**2
  return 98*v**(n-1)*np.sin(x)**2*np.cos(x)**2*np.sqrt((v-1)*(100-v))
 return si.quad(f,0,np.pi/2,epsrel=2e-13)[0]
rhs=(10*s*s-162*s+972)*J(1)/4-(s*s+2*s+270)*J(2)/2+(3*s+42)*J(3)/2
print('Sunrise I4, recurrence',J(4),rhs)
assert abs(rhs-J(4))<1e-11*abs(rhs)
# Four simultaneous conic moments at q=-2, c=2.
w=z*(1-z)
F=w*(4+2*w)
def column(j):
 t=w**j
 for i in range(4):
  t=sy.expand(F*t.diff(z)+(sy.Rational(7,2)-i)*F.diff(z)*t)
 return [sum(c*sy.binomial(2*(n+i),n+i)/2**(n+i) for (n,),c in sy.Poly(t,z).terms()) for i in range(4)]
mat=sy.Matrix([column(j) for j in range(5)]).T
def mod101(q):
 a,b=map(int,sy.fraction(q))
 return a*pow(b,-1,101)%101
print('Angular matrix mod 101',mat.applyfunc(mod101))
assert mat.applyfunc(mod101)==sy.Matrix([[68,31,40,96,70],[48,51,69,31,25],[53,90,65,52,84],[85,1,11,69,41]])
assert mod101(mat[:,:4].det())==18
coefs=list(-mat[:,:4].inv()*mat[:,4])+[1]
assert mat*sy.Matrix(coefs)==sy.zeros(4,1)
print('q=-2, normalized coefficients',coefs)
# Test the Compton residue using the actual kernel and a monomial hard input.
x,xi,n=sy.symbols('x xi n',positive=True)
k=1-x+1/(1-x)-4*x/(xi*(1-x))+4*x**2/(xi**2*(1-x)**2)
r=sy.diff(sy.cancel(k*(x-1)**2)*x**n,x).subs(x,1)
assert sy.cancel(r+1-4/xi-(8+4*n)/xi**2)==0
assert sy.cancel(sy.diff(xi**2*r,xi,2))==-2
assert sy.cancel(sy.diff(xi**4*r**2,xi,4))==24
# A direct angular average and two Bessel representations.
u,v,q,kappa=1.7,.9,.28,.35
theta=np.arange(192)*2*np.pi/192
de=theta[:,None]-theta
X=np.sqrt(u)*np.cos(theta[:,None])+np.sqrt(v)*np.cos(theta)
Y=np.sqrt(u)*np.sin(theta[:,None])+np.sqrt(v)*np.sin(theta)
for A in [1,2]:
 alpha=(A*A-1)/(A*A+1)
 direct=np.mean((1+kappa*np.cos(2*de))*np.exp(-2*q*(A*A*X**2+Y**2)/(1+A*A)))
 w=u+v+2*np.sqrt(u*v)*np.cos(theta)
 reduced=np.mean((1+kappa*np.cos(2*theta))*np.exp(-q*w)*sp.i0(q*alpha*w))
 print('Gaussian angular average',A,direct,reduced)
 assert abs(direct-reduced)<1e-12
 if A==1:
  arg=2*q*np.sqrt(u*v)
  assert abs(direct-np.exp(-q*(u+v))*(sp.i0(arg)+kappa*sp.iv(2,arg)))<1e-12
print('All checks passed. No physical input traces or full GPL word exports were regenerated.')
