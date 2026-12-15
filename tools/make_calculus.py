# Calculus review: flashcards, glossary and practice problems.
# Answers are written as TeX and checked here numerically (finite differences and
# quadrature), so a typo in a formula stops the script. Run: python3 tools/make_calculus.py
import math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
D=lambda s:"$$"+s+"$$"
T=["calculus"]

def d(f,x,h=1e-5): return (f(x+h)-f(x-h))/(2*h)
def quad(f,a,b,n=20000):
    """Simpson's rule."""
    h=(b-a)/n; s=f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n))
    return s*h/3
def same(a,b,tol=1e-6): assert abs(a-b)<=tol*max(1,abs(b)),(a,b)
def check_deriv(f,fp,xs=(0.3,0.7,1.3,2.1)):
    for x in xs: same(d(f,x),fp(x),1e-5)
def check_anti(f,F,a=0.2,b=1.7):
    same(quad(f,a,b),F(b)-F(a),1e-7)

C=[
("How is the derivative $f'(x)$ defined as a limit?",D(r"f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}")+"The slope of the tangent line, or the instantaneous rate of change.","equation",T),
("What is the derivative of $x^n$ (the power rule)?",D(r"\frac{d}{dx}x^n=nx^{n-1}")+"Works for any real $n$, including negative and fractional powers.","equation",T),
("What is the derivative of a product $f(x)\\,g(x)$?",D(r"(fg)'=f'g+fg'"),"equation",T),
("What is the derivative of a quotient $f(x)/g(x)$?",D(r"\left(\frac{f}{g}\right)'=\frac{f'g-fg'}{g^2}"),"equation",T),
("How do you differentiate a function of a function, $f(g(x))$ (the chain rule)?",D(r"\frac{d}{dx}f\big(g(x)\big)=f'\big(g(x)\big)\,g'(x)")+"Derivative of the outside, evaluated at the inside, times the derivative of the inside.","equation",T),
("What are the derivatives of $\\sin x$, $\\cos x$ and $\\tan x$?",D(r"(\sin x)'=\cos x,\quad(\cos x)'=-\sin x,\quad(\tan x)'=\sec^2x"),"equation",T),
("What are the derivatives of $e^{ax}$ and $\\ln x$?",D(r"\frac{d}{dx}e^{ax}=ae^{ax},\qquad\frac{d}{dx}\ln x=\frac1x"),"equation",T),
("What are $\\partial/\\partial t$ and $\\partial/\\partial z$ of $\\cos(\\omega t-\\beta z)$?",D(r"\frac{\partial}{\partial t}=-\omega\sin(\omega t-\beta z),\qquad\frac{\partial}{\partial z}=\beta\sin(\omega t-\beta z)")+"Chain rule, holding the other variable fixed.","equation",T),
("What is a partial derivative?","The rate of change of a function of several variables with respect to one of them, holding all the others constant. $\\partial f/\\partial x$ is the slope of the slice of $f$ along $x$.","concept",T),
("Do mixed partial derivatives depend on the order?",D(r"\frac{\partial^2f}{\partial x\,\partial y}=\frac{\partial^2f}{\partial y\,\partial x}")+"No, for any smooth function (Clairaut's theorem).","equation",T),
("How do you write the total differential $df$ of $f(x,y,z)$?",D(r"df=\frac{\partial f}{\partial x}dx+\frac{\partial f}{\partial y}dy+\frac{\partial f}{\partial z}dz=\nabla f\cdot d\mathbf{l}"),"equation",T),
("How do you estimate the change in $f$ caused by a small change $\\Delta x$?",D(r"\Delta f\approx f'(x)\,\Delta x,\qquad\frac{\Delta f}{f}\approx n\frac{\Delta x}{x}\ \text{ for }f\propto x^n"),"equation",T),
("What does the fundamental theorem of calculus say?",D(r"\int_a^bf'(x)\,dx=f(b)-f(a),\qquad\frac{d}{dx}\int_a^xf(t)\,dt=f(x)"),"equation",T),
("What is the integration by parts formula, and how do you pick $u$?",D(r"\int u\,dv=uv-\int v\,du")+"Pick $u$ by LIATE: logs, inverse trig, algebraic, trig, exponential.","equation",T),
("How does a substitution $u=g(x)$ change an integral?",D(r"\int f\big(g(x)\big)g'(x)\,dx=\int f(u)\,du,\quad u=g(x)")+"Change the limits too for a definite integral.","equation",T),
("What are the antiderivatives of $x^n$, $1/x$ and $e^{ax}$?",D(r"\int x^n\,dx=\frac{x^{n+1}}{n+1},\quad\int\frac{dx}{x}=\ln|x|,\quad\int e^{ax}dx=\frac{e^{ax}}{a}")+"Plus a constant $C$.","equation",T),
("What is $\\int x e^{ax}\\,dx$?",D(r"\int xe^{ax}\,dx=\frac{e^{ax}}{a^2}(ax-1)+C")+"By parts with $u=x$.","equation",T),
("What is the average of $\\sin^2$ or $\\cos^2$ over one period?",D(r"\frac1T\int_0^T\cos^2(\omega t+\phi)\,dt=\frac12")+"Why time-average power has a factor $\\tfrac12$.","equation",T),
("What is $\\int\\dfrac{dx}{x^2+a^2}$?",D(r"\int\frac{dx}{x^2+a^2}=\frac1a\tan^{-1}\frac{x}{a}+C"),"equation",T),
("What is $\\int\\dfrac{dx}{(x^2+a^2)^{3/2}}$? (It appears in the field of a line of charge.)",D(r"\int\frac{dx}{(x^2+a^2)^{3/2}}=\frac{x}{a^2\sqrt{x^2+a^2}}+C"),"equation",T),
("What is $\\int\\dfrac{x\\,dx}{(x^2+a^2)^{3/2}}$? (It appears in the field on the axis of a disk.)",D(r"\int\frac{x\,dx}{(x^2+a^2)^{3/2}}=-\frac{1}{\sqrt{x^2+a^2}}+C")+"Substitute $u=x^2+a^2$.","equation",T),
("What is $\\int\\dfrac{dx}{\\sqrt{x^2+a^2}}$? (It appears in the potential of a line of charge.)",D(r"\int\frac{dx}{\sqrt{x^2+a^2}}=\ln\left(x+\sqrt{x^2+a^2}\right)+C"),"equation",T),
("What is the area element in polar coordinates, and the volume element in cylindrical and spherical coordinates?",D(r"dA=\rho\,d\rho\,d\phi,\quad dv=\rho\,d\rho\,d\phi\,dz,\quad dv=R^2\sin\theta\,dR\,d\theta\,d\phi")+"The extra factors are Jacobians.","equation",T),
("Which small-$x$ approximations (Taylor series about $x=0$) are worth knowing?",D(r"e^x\approx1+x,\quad\sin x\approx x,\quad\cos x\approx1-\frac{x^2}{2},\quad(1+x)^n\approx1+nx")+"For $|x|\\ll1$. Used for far-field and low-loss approximations.","equation",T),
("How does L'Hôpital's rule evaluate a $0/0$ or $\\infty/\\infty$ limit?",D(r"\lim\frac{f}{g}=\lim\frac{f'}{g'}")+"When the limit is $0/0$ or $\\infty/\\infty$.","equation",T),
("What does an indefinite integral $\\int f(x)\\,dx$ mean?","The whole family of antiderivatives $F(x)+C$: every function whose derivative is $f$. They differ only by the constant $C$, which shifts the curve up or down.","concept",T),
("Why does an indefinite integral need $+C$?","The derivative of a constant is zero, so $F(x)$ and $F(x)+C$ have the same derivative. An initial condition such as $F(0)=2$ fixes $C$.","concept",T),
("How do you check an indefinite integral?","Differentiate your answer. You should get back the integrand exactly.","concept",T),
("How do you integrate a sum $af+bg$ (linearity)?",D(r"\int\big(af+bg\big)\,dx=a\int f\,dx+b\int g\,dx"),"equation",T),
("What are $\\int\\sin ax\\,dx$ and $\\int\\cos ax\\,dx$?",D(r"\int\sin ax\,dx=-\frac{\cos ax}{a}+C,\qquad\int\cos ax\,dx=\frac{\sin ax}{a}+C"),"equation",T),
("What are $\\int\\sec^2x\\,dx$ and $\\int\\tan x\\,dx$?",D(r"\int\sec^2x\,dx=\tan x+C,\qquad\int\tan x\,dx=-\ln|\cos x|+C"),"equation",T),
("What is $\\int\\dfrac{dx}{ax+b}$?",D(r"\int\frac{dx}{ax+b}=\frac1a\ln|ax+b|+C"),"equation",T),
("What are $\\int\\sin^2x\\,dx$ and $\\int\\cos^2x\\,dx$?",D(r"\int\sin^2x\,dx=\frac x2-\frac{\sin2x}{4}+C")+D(r"\int\cos^2x\,dx=\frac x2+\frac{\sin2x}{4}+C")+"From the half-angle identities.","equation",T),
("What is $\\int\\dfrac{dx}{\\sqrt{a^2-x^2}}$?",D(r"\int\frac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\frac xa+C"),"equation",T),
("What is $\\int\\dfrac{dx}{x^2-a^2}$? (Use partial fractions.)",D(r"\int\frac{dx}{x^2-a^2}=\frac{1}{2a}\ln\left|\frac{x-a}{x+a}\right|+C"),"equation",T),
("What is $\\int e^{ax}\\sin bx\\,dx$?",D(r"\int e^{ax}\sin bx\,dx=\frac{e^{ax}\left(a\sin bx-b\cos bx\right)}{a^2+b^2}+C")+"By parts twice; the original integral reappears and you solve for it.","equation",T),
]

G=[
("Derivative","f'(x)","","The instantaneous rate of change of a function: the slope of its tangent line.","calcviz",T),
("Partial derivative","\\partial f/\\partial x","","Rate of change with respect to one variable while the others are held fixed.","partials",T),
("Chain rule","","","$\\frac{d}{dx}f(g(x))=f'(g(x))\\,g'(x)$.",None,T),
("Product rule","","","$(fg)'=f'g+fg'$.",None,T),
("Antiderivative","F(x)","","A function whose derivative is $f$. Unique up to an added constant.","calcviz",T),
("Indefinite integral","\\int f\\,dx","","The family of all antiderivatives, $F(x)+C$.","calcviz",T),
("Partial fractions","","","Splitting a rational function into simple fractions that integrate to logs and inverse tangents.",None,T),
("Definite integral","\\int_a^bf\\,dx","","The signed area under $f$ from $a$ to $b$; the limit of Riemann sums.","calcviz",T),
("Riemann sum","","","An approximation of an integral by a sum of thin rectangles, $\\sum f(x_i)\\,\\Delta x$.","calcviz",T),
("Integration by parts","","","$\\int u\\,dv=uv-\\int v\\,du$: trades one integral for an easier one.",None,T),
("Substitution","","","Changing variables, $u=g(x)$, to turn an integral into a simpler one.",None,T),
("Gradient","\\nabla f","","The vector of partial derivatives. It points uphill, with magnitude equal to the steepest slope.","partials",T),
("Total differential","df","","The change in $f$ from small changes in all its variables: $\\sum(\\partial f/\\partial x_i)\\,dx_i$.","partials",T),
("Jacobian","","","The scale factor between coordinate systems in an integral, such as the $\\rho$ in $\\rho\\,d\\rho\\,d\\phi$.",None,T),
("Taylor series","","","A power-series expansion of a function about a point, used to approximate it near that point.",None,T),
]

P=[]
def add(**k): k.setdefault("source","original"); k.setdefault("topics",T); P.append(k)

check_deriv(lambda x:x**3*math.sin(x),lambda x:3*x**2*math.sin(x)+x**3*math.cos(x))
add(difficulty=1,title="Product rule",
 prompt="Differentiate $f(x)=x^3\\sin x$.",
 hints=["Use $(uv)'=u'v+uv'$ with $u=x^3$, $v=\\sin x$."],
 steps=[D(r"f'(x)=(x^3)'\sin x+x^3(\sin x)'"),D(r"f'(x)=3x^2\sin x+x^3\cos x")],
 answers=[{"label":"f'(x)","value":r"3x^2\sin x+x^3\cos x"}],widget="calcviz")

check_deriv(lambda x:x/(x*x+1),lambda x:(1-x*x)/(x*x+1)**2)
add(difficulty=1,title="Quotient rule",
 prompt="Differentiate $f(x)=\\dfrac{x}{x^2+1}$ and find where $f'(x)=0$.",
 hints=["$(f/g)'=(f'g-fg')/g^2$."],
 steps=[D(r"f'(x)=\frac{(1)(x^2+1)-x(2x)}{(x^2+1)^2}=\frac{1-x^2}{(x^2+1)^2}"),"The numerator is zero at $x=\\pm1$: a maximum of $\\tfrac12$ at $x=1$ and a minimum of $-\\tfrac12$ at $x=-1$."],
 answers=[{"label":"f'(x)","value":r"\frac{1-x^2}{(x^2+1)^2}"},{"label":"f'(x)=0","value":r"x=\pm1"}],widget="calcviz")

w,b=3.0,2.0
check_deriv(lambda x:math.exp(-x*x/2),lambda x:-x*math.exp(-x*x/2))
add(difficulty=1,title="Chain rule",
 prompt="Differentiate $g(x)=e^{-x^2/2}$ and $h(t)=\\sin^2(\\omega t)$.",
 hints=["Outside function first, then multiply by the derivative of the inside.","$\\sin^2(\\omega t)=\\big(\\sin(\\omega t)\\big)^2$ has two layers of chain rule."],
 steps=[D(r"g'(x)=e^{-x^2/2}\cdot\frac{d}{dx}\left(-\frac{x^2}{2}\right)=-x\,e^{-x^2/2}"),D(r"h'(t)=2\sin(\omega t)\cdot\cos(\omega t)\cdot\omega=\omega\sin(2\omega t)")],
 answers=[{"label":"g'(x)","value":r"-x\,e^{-x^2/2}"},{"label":"h'(t)","value":r"2\omega\sin\omega t\cos\omega t=\omega\sin2\omega t"}],widget="calcviz")
check_deriv(lambda t:math.sin(w*t)**2,lambda t:w*math.sin(2*w*t))

f=lambda x,y:x*x*y+math.exp(x*y)
fx=lambda x,y:2*x*y+y*math.exp(x*y); fy=lambda x,y:x*x+x*math.exp(x*y); fxy=lambda x,y:2*x+math.exp(x*y)*(1+x*y)
for (x,y) in ((0.4,0.9),(1.1,-0.3)):
    same(d(lambda u:f(u,y),x),fx(x,y),1e-5); same(d(lambda v:f(x,v),y),fy(x,y),1e-5)
    same(d(lambda v:fx(x,v),y),fxy(x,y),1e-5); same(d(lambda u:fy(u,y),x),fxy(x,y),1e-5)
add(difficulty=2,title="Partial derivatives and mixed partials",
 prompt="For $f(x,y)=x^2y+e^{xy}$, find $\\partial f/\\partial x$, $\\partial f/\\partial y$, and check that the two mixed partials agree.",
 hints=["For $\\partial/\\partial x$, treat $y$ as a constant, and the other way round.","$\\frac{\\partial}{\\partial x}e^{xy}=y\\,e^{xy}$ by the chain rule."],
 steps=[D(r"\frac{\partial f}{\partial x}=2xy+y\,e^{xy},\qquad\frac{\partial f}{\partial y}=x^2+x\,e^{xy}"),D(r"\frac{\partial^2f}{\partial y\,\partial x}=\frac{\partial}{\partial y}\left(2xy+ye^{xy}\right)=2x+e^{xy}+xy\,e^{xy}"),D(r"\frac{\partial^2f}{\partial x\,\partial y}=\frac{\partial}{\partial x}\left(x^2+xe^{xy}\right)=2x+e^{xy}+xy\,e^{xy}"),"They agree, as they must for a smooth function."],
 answers=[{"label":r"\partial f/\partial x","value":r"2xy+y\,e^{xy}"},{"label":r"\partial f/\partial y","value":r"x^2+x\,e^{xy}"},{"label":r"\partial^2f/\partial x\partial y","value":r"2x+(1+xy)\,e^{xy}"}],widget="partials")

V=lambda x,y,z:1/math.sqrt(x*x+y*y+z*z)
x0,y0,z0=1.0,2.0,2.0; r0=3.0
Ex=x0/r0**3; Ey=y0/r0**3; Ez=z0/r0**3
same(-d(lambda u:V(u,y0,z0),x0),Ex,1e-6)
add(difficulty=2,title="Field from a potential",
 prompt="The potential of a point charge is proportional to $V=\\dfrac{1}{\\sqrt{x^2+y^2+z^2}}$. Find $\\partial V/\\partial x$, then $\\mathbf{E}=-\\nabla V$ at $(1,2,2)$.",
 hints=["Write $V=(x^2+y^2+z^2)^{-1/2}$ and use the chain rule.","By symmetry the $y$ and $z$ partials have the same form."],
 steps=[D(r"\frac{\partial V}{\partial x}=-\frac12(x^2+y^2+z^2)^{-3/2}(2x)=-\frac{x}{(x^2+y^2+z^2)^{3/2}}"),D(r"\mathbf{E}=-\nabla V=\frac{x\hat{\mathbf{x}}+y\hat{\mathbf{y}}+z\hat{\mathbf{z}}}{(x^2+y^2+z^2)^{3/2}}=\frac{\mathbf{R}}{R^3}"),D(f"R=3:\\qquad\\mathbf{{E}}=\\frac{{(1,2,2)}}{{27}}=({tr(Ex)},\\ {tr(Ey)},\\ {tr(Ez)})"),"It points away from the origin and falls as $1/R^2$, as Coulomb's law says."],
 answers=[{"label":r"\partial V/\partial x","value":r"-\frac{x}{(x^2+y^2+z^2)^{3/2}}"},{"label":r"\mathbf{E}(1,2,2)","value":f"({tr(Ex)},\\ {tr(Ey)},\\ {tr(Ez)})"}],widget="partials",topics=["calculus","electrostatics"])

check_anti(lambda x:x*math.exp(-2*x),lambda x:-(x/2+0.25)*math.exp(-2*x))
add(difficulty=1,title="Integration by parts",
 prompt="Evaluate $\\displaystyle\\int x\\,e^{-2x}\\,dx$.",
 hints=["Take $u=x$ (algebraic) and $dv=e^{-2x}dx$ (exponential)."],
 steps=[D(r"u=x,\quad du=dx,\quad dv=e^{-2x}dx,\quad v=-\tfrac12e^{-2x}"),D(r"\int xe^{-2x}dx=-\tfrac12xe^{-2x}-\int\left(-\tfrac12e^{-2x}\right)dx=-\tfrac12xe^{-2x}-\tfrac14e^{-2x}+C"),D(r"=-\left(\frac{x}{2}+\frac14\right)e^{-2x}+C")],
 answers=[{"label":r"\int xe^{-2x}dx","value":r"-\left(\frac{x}{2}+\frac14\right)e^{-2x}+C"}],widget="calcviz")

same(quad(lambda x:x*math.sin(x),0,math.pi),math.pi)
add(difficulty=1,title="A definite integral by parts",
 prompt="Evaluate $\\displaystyle\\int_0^\\pi x\\sin x\\,dx$.",
 hints=["$u=x$, $dv=\\sin x\\,dx$."],
 steps=[D(r"\int x\sin x\,dx=-x\cos x+\int\cos x\,dx=-x\cos x+\sin x"),D(r"\Big[-x\cos x+\sin x\Big]_0^\pi=(-\pi\cos\pi+0)-(0)=\pi")],
 answers=[{"label":"I","value":r"\pi\approx"+tr(math.pi)}],widget="calcviz")

check_anti(lambda x:x*x*math.cos(x),lambda x:x*x*math.sin(x)+2*x*math.cos(x)-2*math.sin(x))
add(difficulty=2,title="By parts twice",
 prompt="Evaluate $\\displaystyle\\int x^2\\cos x\\,dx$.",
 hints=["Start with $u=x^2$. The integral that is left needs parts again, with $u=x$."],
 steps=[D(r"\int x^2\cos x\,dx=x^2\sin x-\int2x\sin x\,dx"),D(r"\int2x\sin x\,dx=-2x\cos x+\int2\cos x\,dx=-2x\cos x+2\sin x"),D(r"\int x^2\cos x\,dx=x^2\sin x+2x\cos x-2\sin x+C")],
 answers=[{"label":"I","value":r"x^2\sin x+2x\cos x-2\sin x+C"}],widget="calcviz")

check_anti(lambda x:math.log(x),lambda x:x*math.log(x)-x,0.5,3)
add(difficulty=2,title="Integrating ln x",
 prompt="Evaluate $\\displaystyle\\int\\ln x\\,dx$.",
 hints=["There is only one factor. Take $u=\\ln x$ and $dv=dx$."],
 steps=[D(r"u=\ln x,\quad du=\frac{dx}{x},\quad v=x"),D(r"\int\ln x\,dx=x\ln x-\int x\cdot\frac1x\,dx=x\ln x-x+C")],
 answers=[{"label":"I","value":r"x\ln x-x+C"}],widget="calcviz")

same(quad(lambda x:x/(x*x+1),0,1),0.5*math.log(2))
add(difficulty=1,title="Substitution",
 prompt="Evaluate $\\displaystyle\\int_0^1\\frac{x}{x^2+1}\\,dx$.",
 hints=["Let $u=x^2+1$, so $du=2x\\,dx$. Change the limits."],
 steps=[D(r"u=x^2+1,\quad du=2x\,dx,\quad x=0\to u=1,\ x=1\to u=2"),D(f"\\int_1^2\\frac{{1}}{{2u}}\\,du=\\frac12\\ln2={tr(0.5*math.log(2))}")],
 answers=[{"label":"I","value":f"\\tfrac12\\ln2={tr(0.5*math.log(2))}"}],widget="calcviz")

L,a=1.0,0.5; Ival=2*L/(a*a*math.sqrt(L*L+a*a))
same(quad(lambda z:1/(z*z+a*a)**1.5,-L,L),Ival)
add(difficulty=2,title="The line-charge integral",
 prompt="The field at distance $a$ from the middle of a line charge of length $2L$ involves $\\displaystyle\\int_{-L}^{L}\\frac{dz}{(z^2+a^2)^{3/2}}$. Evaluate it in general, then for $L=1\\ \\mathrm{m}$ and $a=0.5\\ \\mathrm{m}$. What happens as $L\\to\\infty$?",
 hints=["Substitute $z=a\\tan\\theta$, so $dz=a\\sec^2\\theta\\,d\\theta$ and $z^2+a^2=a^2\\sec^2\\theta$."],
 steps=[D(r"\int\frac{a\sec^2\theta\,d\theta}{a^3\sec^3\theta}=\frac{1}{a^2}\int\cos\theta\,d\theta=\frac{\sin\theta}{a^2}=\frac{z}{a^2\sqrt{z^2+a^2}}"),D(r"\int_{-L}^{L}\frac{dz}{(z^2+a^2)^{3/2}}=\frac{2L}{a^2\sqrt{L^2+a^2}}"),D(f"L=1,\\ a=0.5:\\qquad\\frac{{2}}{{0.25\\sqrt{{1.25}}}}={tr(Ival)}\\ \\mathrm{{m^{{-2}}}}"),"As $L\\to\\infty$ it tends to $2/a^2$, which gives the infinite line's $E=\\rho_\\ell/(2\\pi\\varepsilon_0a)$."],
 answers=[{"label":"I","value":r"\frac{2L}{a^2\sqrt{L^2+a^2}}"},{"label":r"L=1,\ a=0.5","value":f"{tr(Ival)}\\ \\mathrm{{m^{{-2}}}}"},{"label":r"L\to\infty","value":r"2/a^2"}],widget="charges",topics=["calculus","electrostatics"])

same(quad(lambda t:math.cos(2*math.pi*t+0.7)**2,0,1),0.5)
add(difficulty=1,title="Average of cos squared",
 prompt="Show that the average of $\\cos^2(\\omega t+\\phi)$ over one period $T=2\\pi/\\omega$ is $\\tfrac12$. Use it to find the average power in a $50\\ \\Omega$ resistor with $v(t)=10\\cos\\omega t\\ \\mathrm{V}$.",
 hints=["Use $\\cos^2\\theta=\\tfrac12(1+\\cos2\\theta)$. The $\\cos2\\theta$ part averages to zero over a period."],
 steps=[D(r"\frac1T\int_0^T\frac{1+\cos(2\omega t+2\phi)}{2}\,dt=\frac12+0=\frac12"),D(r"P_{\mathrm{av}}=\frac{1}{T}\int_0^T\frac{v^2}{R}dt=\frac{10^2}{50}\cdot\frac12=1\ \mathrm{W}")],
 answers=[{"label":r"\langle\cos^2\rangle","value":r"\tfrac12"},{"label":r"P_{\mathrm{av}}","value":r"1\ \mathrm{W}"}],widget="calcviz")

a=0.1; Q=2*math.pi*a**3/3
same(quad(lambda r:r*r*2*math.pi,0,a),Q)
add(difficulty=2,title="Charge on a disk, in polar coordinates",
 prompt="A disk of radius $a=10\\ \\mathrm{cm}$ carries surface charge $\\rho_s=\\rho\\ \\mathrm{C/m^2}$ ($\\rho$ in metres). Find the total charge.",
 hints=["$dA=\\rho\\,d\\rho\\,d\\phi$: do not forget the $\\rho$.","$Q=\\int_0^{2\\pi}\\int_0^a\\rho_s\\,\\rho\\,d\\rho\\,d\\phi$."],
 steps=[D(r"Q=\int_0^{2\pi}\!\!\int_0^a \rho\cdot \rho\,d\rho\,d\phi=2\pi\frac{a^3}{3}"),D(f"Q=\\frac{{2\\pi(0.1)^3}}{{3}}={teng(Q,'C')}")],
 answers=[{"label":"Q","value":teng(Q,'C')}],widget=None,topics=["calculus","electrostatics"])

add(difficulty=1,title="Small changes with the differential",
 prompt="A parallel-plate capacitor has $C=\\varepsilon A/d$. If the gap $d$ grows by 1%, by about what percentage does $C$ change? If both $A$ and $d$ grow by 1%?",
 hints=["$\\dfrac{\\Delta C}{C}\\approx\\dfrac{\\partial C}{\\partial A}\\dfrac{\\Delta A}{C}+\\dfrac{\\partial C}{\\partial d}\\dfrac{\\Delta d}{C}$."],
 steps=[D(r"\frac{\partial C}{\partial d}=-\frac{\varepsilon A}{d^2}\ \Rightarrow\ \frac{\Delta C}{C}\approx-\frac{\Delta d}{d}=-1\%"),D(r"\frac{\Delta C}{C}\approx\frac{\Delta A}{A}-\frac{\Delta d}{d}=1\%-1\%=0")],
 answers=[{"label":r"\Delta d=1\%","value":r"\Delta C\approx-1\%"},{"label":r"\Delta A=\Delta d=1\%","value":r"\Delta C\approx0"}],widget=None)

check_anti(lambda x:3*x*x-4/x+2*math.exp(2*x),lambda x:x**3-4*math.log(x)+math.exp(2*x))
add(difficulty=1,title="Term by term",
 prompt="Find $\\displaystyle\\int\\left(3x^2-\\frac4x+2e^{2x}\\right)dx$.",
 hints=["Integrate each term separately; one constant $C$ covers them all."],
 steps=[D(r"\int3x^2\,dx=x^3,\qquad\int\frac4x\,dx=4\ln|x|,\qquad\int2e^{2x}\,dx=e^{2x}"),D(r"\int\left(3x^2-\frac4x+2e^{2x}\right)dx=x^3-4\ln|x|+e^{2x}+C"),"Check: the derivative is $3x^2-4/x+2e^{2x}$."],
 answers=[{"label":"I","value":r"x^3-4\ln|x|+e^{2x}+C"}],widget="calcviz")

check_anti(lambda x:math.cos(3*x+1),lambda x:math.sin(3*x+1)/3)
add(difficulty=1,title="A shifted cosine",
 prompt="Find $\\displaystyle\\int\\cos(3x+1)\\,dx$.",
 hints=["Let $u=3x+1$, so $dx=du/3$."],
 steps=[D(r"\int\cos u\,\frac{du}{3}=\frac{\sin u}{3}+C=\frac{\sin(3x+1)}{3}+C")],
 answers=[{"label":"I","value":r"\tfrac13\sin(3x+1)+C"}],widget="calcviz")

check_anti(lambda x:math.sin(x)**2,lambda x:x/2-math.sin(2*x)/4)
add(difficulty=2,title="Sine squared",
 prompt="Find $\\displaystyle\\int\\sin^2x\\,dx$.",
 hints=["Use $\\sin^2x=\\tfrac12(1-\\cos2x)$ first."],
 steps=[D(r"\int\sin^2x\,dx=\int\frac{1-\cos2x}{2}\,dx=\frac x2-\frac{\sin2x}{4}+C")],
 answers=[{"label":"I","value":r"\frac x2-\frac{\sin2x}{4}+C"}],widget="calcviz")

check_anti(lambda x:x*math.sqrt(x*x+1),lambda x:(x*x+1)**1.5/3)
add(difficulty=1,title="Substitution in an indefinite integral",
 prompt="Find $\\displaystyle\\int x\\sqrt{x^2+1}\\,dx$.",
 hints=["$u=x^2+1$, $du=2x\\,dx$. Put $x$ back at the end."],
 steps=[D(r"\int\sqrt u\,\frac{du}{2}=\frac12\cdot\frac23u^{3/2}+C"),D(r"=\frac13\left(x^2+1\right)^{3/2}+C")],
 answers=[{"label":"I","value":r"\tfrac13(x^2+1)^{3/2}+C"}],widget=None)

check_anti(lambda x:1/(x*x-1),lambda x:0.5*math.log(abs((x-1)/(x+1))),1.5,4)
add(difficulty=2,title="Partial fractions",
 prompt="Find $\\displaystyle\\int\\frac{dx}{x^2-1}$.",
 hints=["Write $\\dfrac{1}{(x-1)(x+1)}=\\dfrac{A}{x-1}+\\dfrac{B}{x+1}$ and solve for $A$ and $B$."],
 steps=[D(r"1=A(x+1)+B(x-1):\quad x=1\Rightarrow A=\tfrac12,\quad x=-1\Rightarrow B=-\tfrac12"),D(r"\int\left(\frac{1/2}{x-1}-\frac{1/2}{x+1}\right)dx=\frac12\ln|x-1|-\frac12\ln|x+1|+C"),D(r"=\frac12\ln\left|\frac{x-1}{x+1}\right|+C")],
 answers=[{"label":"I","value":r"\frac12\ln\left|\frac{x-1}{x+1}\right|+C"}],widget=None)

check_anti(lambda x:math.exp(x)*math.sin(x),lambda x:math.exp(x)*(math.sin(x)-math.cos(x))/2)
add(difficulty=3,title="The integral that comes back",
 prompt="Find $\\displaystyle\\int e^x\\sin x\\,dx$.",
 hints=["Integrate by parts twice. After the second time, the original integral appears on the right.","Call the integral $I$, move it to the left side and solve."],
 steps=[D(r"I=\int e^x\sin x\,dx=e^x\sin x-\int e^x\cos x\,dx"),D(r"\int e^x\cos x\,dx=e^x\cos x+\int e^x\sin x\,dx=e^x\cos x+I"),D(r"I=e^x\sin x-e^x\cos x-I\ \Rightarrow\ 2I=e^x(\sin x-\cos x)"),D(r"I=\frac{e^x(\sin x-\cos x)}{2}+C")],
 answers=[{"label":"I","value":r"\tfrac12e^x(\sin x-\cos x)+C"}],widget=None)

check_anti(lambda x:1/math.sqrt(4-x*x),lambda x:math.asin(x/2),-1.5,1.5)
add(difficulty=2,title="An inverse sine",
 prompt="Find $\\displaystyle\\int\\frac{dx}{\\sqrt{4-x^2}}$.",
 hints=["Match it to $\\int dx/\\sqrt{a^2-x^2}$, or substitute $x=2\\sin\\theta$."],
 steps=[D(r"x=2\sin\theta,\quad dx=2\cos\theta\,d\theta,\quad\sqrt{4-x^2}=2\cos\theta"),D(r"\int\frac{2\cos\theta\,d\theta}{2\cos\theta}=\theta+C=\sin^{-1}\frac x2+C")],
 answers=[{"label":"I","value":r"\sin^{-1}(x/2)+C"}],widget=None)

Fi=lambda x:3*x*x+math.sin(x)+2
check_deriv(Fi,lambda x:6*x+math.cos(x)); same(Fi(0),2)
add(difficulty=1,title="Fixing the constant",
 prompt="Find $F(x)$ if $F'(x)=6x+\\cos x$ and $F(0)=2$.",
 hints=["Integrate to get the family $F(x)+C$, then use $F(0)=2$ to pick $C$."],
 steps=[D(r"F(x)=\int(6x+\cos x)\,dx=3x^2+\sin x+C"),D(r"F(0)=0+0+C=2\ \Rightarrow\ C=2"),D(r"F(x)=3x^2+\sin x+2")],
 answers=[{"label":"F(x)","value":r"3x^2+\sin x+2"}],widget="calcviz")

write_unit("calculus-review","Calculus review",C,G,P)
