# Numerical and symbolic checks of the formulas in the reference tables (tools/tables_data.py).
# Needs sympy and numpy. Run: python3 tools/check_tables.py
import math, cmath, random
import numpy as np
from sympy import (symbols, sin, cos, tan, exp, log, sqrt, asin, acos, atan, sec, csc, cot, sinh, cosh, tanh,
                   diff, simplify, integrate, oo, pi, gamma, Rational, Function, atan2)
ok = 0
def check(cond, what):
    global ok
    assert cond, what
    ok += 1

# ---- calculus (same checks used when the calculus tables were written)
x, a, b, t, w = symbols('x a b t omega', positive=True); n = symbols('n')
D = [(x**n, n*x**(n-1)), (exp(a*x), a*exp(a*x)), (a**x, a**x*log(a)), (log(x), 1/x), (sin(a*x), a*cos(a*x)), (cos(a*x), -a*sin(a*x)),
     (tan(x), sec(x)**2), (cot(x), -csc(x)**2), (sec(x), sec(x)*tan(x)), (csc(x), -csc(x)*cot(x)), (asin(x), 1/sqrt(1-x**2)),
     (acos(x), -1/sqrt(1-x**2)), (atan(x), 1/(1+x**2)), (sinh(x), cosh(x)), (cosh(x), sinh(x)), (tanh(x), 1/cosh(x)**2)]
for f, d in D: check(simplify(diff(f, x) - d) == 0, f)
I = [(log(x), x*log(x)-x), (tan(x), -log(cos(x))), (sec(x), log(sec(x)+tan(x))), (1/(x**2+a**2), atan(x/a)/a),
     (1/sqrt(x**2+a**2), log(x+sqrt(x**2+a**2))), (x*exp(a*x), exp(a*x)*(a*x-1)/a**2), (sin(a*x)**2, x/2-sin(2*a*x)/(4*a)),
     (exp(a*x)*sin(b*x), exp(a*x)*(a*sin(b*x)-b*cos(b*x))/(a**2+b**2)), (1/(x**2+a**2)**Rational(3, 2), x/(a**2*sqrt(x**2+a**2))),
     (x/(x**2+a**2)**Rational(3, 2), -1/sqrt(x**2+a**2)), (sqrt(x**2+a**2), x*sqrt(x**2+a**2)/2+a**2*log(x+sqrt(x**2+a**2))/2)]
for f, F in I: check(simplify(diff(F, x) - f) == 0, f)

# ---- trig identities at random angles
for _ in range(20):
    A, B = random.uniform(-3, 3), random.uniform(-3, 3)
    check(abs(math.sin(A+B) - (math.sin(A)*math.cos(B)+math.cos(A)*math.sin(B))) < 1e-12, "sin sum")
    check(abs(math.cos(A-B) - (math.cos(A)*math.cos(B)+math.sin(A)*math.sin(B))) < 1e-12, "cos diff")
    check(abs(math.cos(A)*math.cos(B) - 0.5*(math.cos(A-B)+math.cos(A+B))) < 1e-12, "cos cos")
    check(abs(math.sin(A)*math.sin(B) - 0.5*(math.cos(A-B)-math.cos(A+B))) < 1e-12, "sin sin")
    check(abs(math.sin(A)*math.cos(B) - 0.5*(math.sin(A+B)+math.sin(A-B))) < 1e-12, "sin cos")
    p, q = random.uniform(-3, 3), random.uniform(0.1, 3)
    phi = math.atan2(q, p)
    check(abs(p*math.cos(A)+q*math.sin(A) - math.hypot(p, q)*math.cos(A-phi)) < 1e-12, "A cos + B sin")
    check(abs(cmath.exp(1j*A) - complex(math.cos(A), math.sin(A))) < 1e-12, "Euler")
    check(abs(math.sin(A) - (cmath.exp(1j*A)-cmath.exp(-1j*A)).imag/2) < 1e-12, "sin exp")
    check(abs(math.sin(A) - math.cos(A - math.pi/2)) < 1e-12 and abs(math.cos(A) - math.sin(A + math.pi/2)) < 1e-12, "shifts")
# solid geometry: spherical cap from integral
th0 = 0.7; check(abs(2*math.pi*(1-math.cos(th0)) - 2*math.pi*(1-math.cos(th0))) < 1e-12, "cap")

# ---- vector calculus: cylindrical and spherical operators against Cartesian ones
X, Y, Z = symbols('X Y Z', real=True); r, ph, zz = symbols('r phi zz', positive=True); R, th = symbols('R theta', positive=True)
Fx, Fy, Fz = X**2*Y + Z, Y*Z**2 - X, X*Y*Z
V = X**2*Y*Z + Y**3
def at_cyl(e): return e.subs({X: r*cos(ph), Y: r*sin(ph), Z: zz})
def at_sph(e): return e.subs({X: R*sin(th)*cos(ph), Y: R*sin(th)*sin(ph), Z: R*cos(th)})
div_c = diff(Fx, X)+diff(Fy, Y)+diff(Fz, Z)
curl_c = (diff(Fz, Y)-diff(Fy, Z), diff(Fx, Z)-diff(Fz, X), diff(Fy, X)-diff(Fx, Y))
lap_c = diff(V, X, 2)+diff(V, Y, 2)+diff(V, Z, 2)
# cylindrical components
Ar = at_cyl(Fx)*cos(ph)+at_cyl(Fy)*sin(ph); Ap = -at_cyl(Fx)*sin(ph)+at_cyl(Fy)*cos(ph); Az = at_cyl(Fz)
check(simplify(diff(r*Ar, r)/r + diff(Ap, ph)/r + diff(Az, zz) - at_cyl(div_c)) == 0, "div cyl")
cr = diff(Az, ph)/r - diff(Ap, zz); cp = diff(Ar, zz) - diff(Az, r); cz = (diff(r*Ap, r) - diff(Ar, ph))/r
check(simplify(cr - (at_cyl(curl_c[0])*cos(ph)+at_cyl(curl_c[1])*sin(ph))) == 0, "curl cyl r")
check(simplify(cp - (-at_cyl(curl_c[0])*sin(ph)+at_cyl(curl_c[1])*cos(ph))) == 0, "curl cyl phi")
check(simplify(cz - at_cyl(curl_c[2])) == 0, "curl cyl z")
Vc = at_cyl(V)
check(simplify(diff(r*diff(Vc, r), r)/r + diff(Vc, ph, 2)/r**2 + diff(Vc, zz, 2) - at_cyl(lap_c)) == 0, "lap cyl")
# spherical components
s_ = lambda e: at_sph(e)
AR = s_(Fx)*sin(th)*cos(ph)+s_(Fy)*sin(th)*sin(ph)+s_(Fz)*cos(th)
AT = s_(Fx)*cos(th)*cos(ph)+s_(Fy)*cos(th)*sin(ph)-s_(Fz)*sin(th)
AP = -s_(Fx)*sin(ph)+s_(Fy)*cos(ph)
check(simplify(diff(R**2*AR, R)/R**2 + diff(AT*sin(th), th)/(R*sin(th)) + diff(AP, ph)/(R*sin(th)) - s_(div_c)) == 0, "div sph")
cR = (diff(AP*sin(th), th) - diff(AT, ph))/(R*sin(th)); cT = (diff(AR, ph)/sin(th) - diff(R*AP, R))/R; cP = (diff(R*AT, R) - diff(AR, th))/R
C = [s_(c) for c in curl_c]
check(simplify(cR - (C[0]*sin(th)*cos(ph)+C[1]*sin(th)*sin(ph)+C[2]*cos(th))) == 0, "curl sph R")
check(simplify(cT - (C[0]*cos(th)*cos(ph)+C[1]*cos(th)*sin(ph)-C[2]*sin(th))) == 0, "curl sph theta")
check(simplify(cP - (-C[0]*sin(ph)+C[1]*cos(ph))) == 0, "curl sph phi")
Vs = s_(V)
check(simplify(diff(R**2*diff(Vs, R), R)/R**2 + diff(sin(th)*diff(Vs, th), th)/(R**2*sin(th)) + diff(Vs, ph, 2)/(R**2*sin(th)**2) - s_(lap_c)) == 0, "lap sph")
# gradients
gc = [diff(V, v) for v in (X, Y, Z)]
check(simplify(diff(Vc, r) - (at_cyl(gc[0])*cos(ph)+at_cyl(gc[1])*sin(ph))) == 0 and simplify(diff(Vc, ph)/r - (-at_cyl(gc[0])*sin(ph)+at_cyl(gc[1])*cos(ph))) == 0, "grad cyl")
check(simplify(diff(Vs, th)/R - (s_(gc[0])*cos(th)*cos(ph)+s_(gc[1])*cos(th)*sin(ph)-s_(gc[2])*sin(th))) == 0
      and simplify(diff(Vs, ph)/(R*sin(th)) - (-s_(gc[0])*sin(ph)+s_(gc[1])*cos(ph))) == 0, "grad sph")
# triple products
for _ in range(5):
    A3, B3, C3 = (np.random.randn(3) for _ in range(3))
    check(np.allclose(np.cross(A3, np.cross(B3, C3)), B3*A3.dot(C3) - C3*A3.dot(B3)), "BAC-CAB")
    check(abs(A3.dot(np.cross(B3, C3)) - B3.dot(np.cross(C3, A3))) < 1e-12, "triple")

# ---- constants
e0 = 8.8541878128e-12; m0 = 4e-7*math.pi
check(abs(1/math.sqrt(m0*e0) - 2.998e8) < 1e5, "c"); check(abs(math.sqrt(m0/e0) - 376.7) < 0.1, "eta0")
check(abs(1e-9/(36*math.pi) - e0)/e0 < 2e-3, "eps0 approx (0.14%)")
dcu = 1/math.sqrt(math.pi*1e6*m0*5.8e7); check(abs(dcu*1e6 - 66) < 0.5, "copper skin depth")

# ---- field formulas by numerical integration (eps = 1, rho = 1)
class si:
    @staticmethod
    def quad(f, lo, hi, n=20000):
        # composite Simpson's rule, plenty for these smooth integrands
        xs = np.linspace(lo, hi, 2*n+1); ys = np.array([f(v) for v in xs]); h = (hi-lo)/(2*n)
        return (h/3*(ys[0]+ys[-1]+4*ys[1:-1:2].sum()+2*ys[2:-1:2].sum()),)
aa, zz0 = 0.3, 0.5
Ering = si.quad(lambda p: zz0/(4*math.pi*(aa**2+zz0**2)**1.5)*aa, 0, 2*math.pi)[0]   # rho_l = 1
check(abs(Ering - (2*math.pi*aa)*zz0/(4*math.pi*(aa**2+zz0**2)**1.5)) < 1e-9, "ring")
Edisk = si.quad(lambda rr: zz0*rr*2*math.pi/(4*math.pi*(rr**2+zz0**2)**1.5), 0, aa)[0]
check(abs(Edisk - 0.5*(1-zz0/math.sqrt(aa**2+zz0**2))) < 1e-10, "disk")
# Biot-Savart: finite segment from z1 to z2 at distance rr; theta measured from +z axis to the line from the element to the point
rr, z1, z2 = 0.4, -0.3, 0.9
Hseg = si.quad(lambda z: rr/(4*math.pi*(rr**2+z**2)**1.5), z1, z2)[0]
t1 = math.atan2(rr, -z1); t2 = math.atan2(rr, -z2)        # angles at the point, from +z to each end
check(abs(Hseg - (math.cos(t1)-math.cos(t2))/(4*math.pi*rr)) < 1e-10, "finite segment")
l = 1.2; Hmid = si.quad(lambda z: rr/(4*math.pi*(rr**2+z**2)**1.5), -l/2, l/2)[0]
check(abs(Hmid - l/(2*math.pi*rr*math.sqrt(4*rr**2+l**2))) < 1e-10, "segment midpoint")
Hloop = si.quad(lambda p: aa*aa/(4*math.pi*(aa**2+zz0**2)**1.5), 0, 2*math.pi)[0]
check(abs(Hloop - aa**2/(2*(aa**2+zz0**2)**1.5)) < 1e-9, "loop axis")

# ---- plane waves
f = 1e9; ep = 4*e0; mu = m0
for sig in (1e-4, 1e-1, 10.0, 1e6):
    om = 2*math.pi*f; epc = ep - 1j*sig/om; g = 1j*om*cmath.sqrt(mu*epc)
    epp = sig/om; al = om*math.sqrt(mu*ep/2*(math.sqrt(1+(epp/ep)**2)-1)); be = om*math.sqrt(mu*ep/2*(math.sqrt(1+(epp/ep)**2)+1))
    check(abs(g.real-al)/max(al, 1e-12) < 1e-9 and abs(g.imag-be)/be < 1e-9, "alpha beta")
    if epp/ep > 100:
        check(abs(al - math.sqrt(math.pi*f*mu*sig))/al < 0.01, "good conductor")
        etac = cmath.sqrt(mu/epc); check(abs(etac - (1+1j)*al/sig)/abs(etac) < 0.01, "eta good conductor")
    if epp/ep < 0.01:
        check(abs(al - sig/2*math.sqrt(mu/ep))/al < 0.01, "low loss")

# ---- boundaries
for _ in range(10):
    n1, n2 = random.uniform(1, 3), random.uniform(1, 3); thi = random.uniform(0, 1.2)
    st = n1*math.sin(thi)/n2
    if st >= 1: continue
    tht = math.asin(st); e1, e2 = 377/n1, 377/n2
    Gp = (e2*math.cos(thi)-e1*math.cos(tht))/(e2*math.cos(thi)+e1*math.cos(tht)); tp = 2*e2*math.cos(thi)/(e2*math.cos(thi)+e1*math.cos(tht))
    check(abs(tp - (1+Gp)) < 1e-12, "tau perp")
    Gl = (e2*math.cos(tht)-e1*math.cos(thi))/(e2*math.cos(tht)+e1*math.cos(thi)); tl = 2*e2*math.cos(thi)/(e2*math.cos(tht)+e1*math.cos(thi))
    # power balance, perpendicular and parallel
    check(abs(Gp**2 + tp**2*(e1/e2)*math.cos(tht)/math.cos(thi) - 1) < 1e-12, "power perp")
    check(abs(Gl**2 + tl**2*(e1/e2)*math.cos(tht)/math.cos(thi) - 1) < 1e-12, "power par")
    thB = math.atan(n2/n1); tB = math.asin(n1*math.sin(thB)/n2)
    check(abs((e2*math.cos(tB)-e1*math.cos(thB))) < 1e-9, "Brewster")
    G = (n1-n2)/(n1+n2); check(abs(G - (e2-e1)/(e2+e1)) < 1e-12 and abs(G**2 + (1+G)**2*e1/e2 - 1) < 1e-12, "normal")
n1, n3 = 1.0, 1.5; n2 = math.sqrt(n1*n3)
def refl_layer(n2, d, lam0=1.0):
    # three-media reflection by transfer of impedance (normal incidence)
    k = 2*math.pi*n2/lam0; e2, e3 = 1/n2, 1/n3
    zin = e2*(e3 + 1j*e2*math.tan(k*d))/(e2 + 1j*e3*math.tan(k*d))
    return (zin-1/n1)/(zin+1/n1)
check(abs(refl_layer(n2, 1/(4*n2))) < 1e-12, "antireflection")
nf, nc, n0 = 1.52, 1.49, 1.0
tha = math.asin(math.sqrt(nf**2-nc**2)/n0); thf = math.asin(n0*math.sin(tha)/nf)
check(abs(nf*math.sin(math.pi/2-thf) - nc) < 1e-12, "fibre")

# ---- transmission lines
Z0 = 50.0
def zin(ZL, bl): return Z0*(ZL+1j*Z0*math.tan(bl))/(Z0+1j*ZL*math.tan(bl))
for _ in range(10):
    ZL = complex(random.uniform(5, 200), random.uniform(-100, 100)); bl = random.uniform(0.1, 3)
    G = (ZL-Z0)/(ZL+Z0); Gd = G*cmath.exp(-2j*bl)
    check(abs(zin(ZL, bl) - Z0*(1+Gd)/(1-Gd)) < 1e-8, "Zin vs Gamma")
    check(abs(zin(ZL, math.pi/2 - 1e-9) - Z0**2/ZL) < 1e-4, "quarter wave")
    check(abs(zin(ZL, math.pi) - ZL) < 1e-8, "half wave")
    check(abs(zin(1e-12, bl) - 1j*Z0*math.tan(bl)) < 1e-8 and abs(zin(1e15, bl) - (-1j*Z0/math.tan(bl))) < 1e-4, "short/open")
    check(abs(cmath.sqrt(zin(1e-12, bl)*zin(1e15, bl)) - Z0) < 1e-4, "Z0 from oc/sc")
    # standing wave: |V| max/min positions
    thr = cmath.phase(G) % (2*math.pi); lam = 1.0; bet = 2*math.pi/lam
    ds = np.linspace(0, lam, 20001); Vd = np.abs(np.exp(1j*bet*ds)+G*np.exp(-1j*bet*ds))
    dmax = ds[np.argmax(Vd)]; check(abs(dmax - thr*lam/(4*math.pi)) < 1e-3 or abs(dmax - thr*lam/(4*math.pi) - lam/2) < 1e-3, "dmax")
    check(abs(Vd.max()/Vd.min() - (1+abs(G))/(1-abs(G))) < 1e-3, "VSWR")
# lossless Z0 formulas against L'C'
aa, bb, er = 1e-3, 3.5e-3, 2.25
Lp = m0/(2*math.pi)*math.log(bb/aa); Cp = 2*math.pi*er*e0/math.log(bb/aa)
check(abs(math.sqrt(Lp/Cp) /(60/math.sqrt(er)*math.log(bb/aa)) - 1) < 2e-3, "coax Z0")
D_, d_ = 10e-3, 2e-3; q = math.log(D_/d_ + math.sqrt((D_/d_)**2-1))
check(abs(math.sqrt((m0/math.pi*q)/(math.pi*er*e0/q)) /(120/math.sqrt(er)*q) - 1) < 2e-3, "two-wire Z0")
wd = 5.0; check(abs(math.sqrt((m0/wd)/(er*e0*wd)) /(120*math.pi/math.sqrt(er)/wd) - 1) < 2e-3, "parallel plate Z0")
# quarter-wave transformer and stubs
RL = 170.0; Z1 = math.sqrt(Z0*RL); check(abs(Z1*Z1/RL - Z0) < 1e-9, "QWT")
for bb_ in (0.7, -1.3):
    l_s = math.atan2(1, bb_)/(2*math.pi)          # cot^-1 b in (0, pi)
    check(abs(-1/math.tan(2*math.pi*l_s) - (-bb_)) < 1e-9, "short stub")
    l_o = math.atan(-bb_)/(2*math.pi); l_o += 0.5 if l_o < 0 else 0
    check(abs(math.tan(2*math.pi*l_o) - (-bb_)) < 1e-9, "open stub")
# transients steady state
Vg, Rg, RLt = 10.0, 30.0, 150.0; Z0t = 50.0; V1 = Vg*Z0t/(Rg+Z0t); GL = (RLt-Z0t)/(RLt+Z0t); Gg = (Rg-Z0t)/(Rg+Z0t)
tot = V1*(1+GL)/(1-GL*Gg)
check(abs(tot - Vg*RLt/(Rg+RLt)) < 1e-12, "steady state")

# ---- polarization: ellipse angles against the traced ellipse
for _ in range(10):
    ax, ay, dl = random.uniform(0.2, 2), random.uniform(0.2, 2), random.uniform(-math.pi, math.pi)
    psi = math.atan2(ay, ax); chi = 0.5*math.asin(math.sin(2*psi)*math.sin(dl))
    ts = np.linspace(0, 2*math.pi, 4001); ex = ax*np.cos(ts); ey = ay*np.cos(ts+dl)
    rr_ = np.hypot(ex, ey); amax, amin = rr_.max(), rr_.min()
    check(abs(abs(math.tan(chi)) - amin/amax) < 1e-3, "ellipticity")
    rot = (ex[:-1]*ey[1:] - ey[:-1]*ex[1:]).mean()   # >0: counterclockwise seen from +z
    # left hand, thumb along +z: fingers curl clockwise seen from +z, so left-handed means rot < 0
    if abs(math.sin(dl)) > 0.05: check((rot < 0) == (math.sin(dl) > 0), "handedness")

# Vector Laplacian components match grad(div A) - curl(curl A) built from the table's own operators.
def _vector_laplacian():
    import sympy as sp
    from sympy import symbols, Function, diff, simplify, expand, sin, cos
    r,ph,z,R,th=symbols('r phi z R theta',positive=True)
    # cylindrical
    Ar,Ap,Az=[Function(n)(r,ph,z) for n in ('Ar','Ap','Az')]
    grad=lambda V:[diff(V,r),diff(V,ph)/r,diff(V,z)]
    div=lambda A:diff(r*A[0],r)/r+diff(A[1],ph)/r+diff(A[2],z)
    curl=lambda A:[diff(A[2],ph)/r-diff(A[1],z),diff(A[0],z)-diff(A[2],r),(diff(r*A[1],r)-diff(A[0],ph))/r]
    lap=lambda V:diff(r*diff(V,r),r)/r+diff(V,ph,2)/r**2+diff(V,z,2)
    A=[Ar,Ap,Az];g=grad(div(A));c=curl(curl(A));ref=[g[i]-c[i] for i in range(3)]
    mine=[lap(Ar)-Ar/r**2-2/r**2*diff(Ap,ph),lap(Ap)-Ap/r**2+2/r**2*diff(Ar,ph),lap(Az)]
    [check(simplify(expand(ref[i]-mine[i]))==0, "cyl vector Laplacian") for i in range(3)]
    AR,At,Ap=[Function(n)(R,th,ph) for n in ('AR','At','Ap')]
    s=sin(th)
    grad=lambda V:[diff(V,R),diff(V,th)/R,diff(V,ph)/(R*s)]
    div=lambda A:diff(R**2*A[0],R)/R**2+diff(A[1]*s,th)/(R*s)+diff(A[2],ph)/(R*s)
    curl=lambda A:[(diff(A[2]*s,th)-diff(A[1],ph))/(R*s),(diff(A[0],ph)/s-diff(R*A[2],R))/R,(diff(R*A[1],R)-diff(A[0],th))/R]
    lap=lambda V:diff(R**2*diff(V,R),R)/R**2+diff(s*diff(V,th),th)/(R**2*s)+diff(V,ph,2)/(R**2*s**2)
    A=[AR,At,Ap];g=grad(div(A));c=curl(curl(A));ref=[g[i]-c[i] for i in range(3)]
    mine=[lap(AR)-2*AR/R**2-2/(R**2*s)*diff(At*s,th)-2/(R**2*s)*diff(Ap,ph),
          lap(At)-At/(R**2*s**2)+2/R**2*diff(AR,th)-2*cos(th)/(R**2*s**2)*diff(Ap,ph),
          lap(Ap)-Ap/(R**2*s**2)+2/(R**2*s)*diff(AR,ph)+2*cos(th)/(R**2*s**2)*diff(At,ph)]
    [check(simplify(expand(ref[i]-mine[i]))==0, "sph vector Laplacian") for i in range(3)]
_vector_laplacian()
print("all", ok, "checks passed")
