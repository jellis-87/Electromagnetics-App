# Trigonometry and geometry review: flashcards, glossary and practice problems.
# Every numeric answer is computed here, and identities are spot-checked at several
# angles, so a typo in a formula stops the script. Run: python3 tools/make_trig.py
import math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
D=lambda s:"$$"+s+"$$"
T=["trig"]
deg,rad=math.degrees,math.radians
def same(a,b,tol=1e-9): assert abs(a-b)<=tol*max(1,abs(b)),(a,b)
def ident(lhs,rhs,args=((0.3,1.1),(2.2,-0.7),(4.0,5.5))):
    for a,b in args: same(lhs(a,b),rhs(a,b))
S,Co,Ta=math.sin,math.cos,math.tan
def quad(f,a,b,n=20000):
    h=(b-a)/n; return (f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))*h/3

# identities used on the cards, checked numerically
ident(lambda a,b:S(a+b),lambda a,b:S(a)*Co(b)+Co(a)*S(b))
ident(lambda a,b:Co(a+b),lambda a,b:Co(a)*Co(b)-S(a)*S(b))
ident(lambda a,b:S(2*a),lambda a,b:2*S(a)*Co(a))
ident(lambda a,b:Co(2*a),lambda a,b:1-2*S(a)**2)
ident(lambda a,b:Co(a)*Co(b),lambda a,b:0.5*(Co(a-b)+Co(a+b)))
ident(lambda a,b:S(a)*Co(b),lambda a,b:0.5*(S(a+b)+S(a-b)))
ident(lambda a,b:1+Ta(a)**2,lambda a,b:1/Co(a)**2)
ident(lambda a,b:S(a),lambda a,b:Co(a-math.pi/2))
ident(lambda a,b:Co(a+math.pi/2),lambda a,b:-S(a))
ident(lambda a,b:3*Co(a)+4*S(a),lambda a,b:5*Co(a-math.atan2(4,3)))

C=[
("What do sine, cosine and tangent equal in a right triangle (SOH CAH TOA)?",D(r"\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}},\quad\cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}},\quad\tan\theta=\frac{\text{opposite}}{\text{adjacent}}")+"For an acute angle $\\theta$ in a right triangle.","equation",T),
("How do you convert between degrees and radians?",D(r"\theta_{\text{rad}}=\theta_{\deg}\cdot\frac{\pi}{180},\qquad\theta_{\deg}=\theta_{\text{rad}}\cdot\frac{180}{\pi}")+"$1\\ \\text{rad}\\approx57.3^\\circ$. Calculators and code expect radians for $\\sin$ and $\\cos$.","equation",T),
("How does the unit circle define $\\sin$ and $\\cos$?","The point at angle $\\theta$ (counterclockwise from $+x$) on a circle of radius 1 is $(\\cos\\theta,\\sin\\theta)$. That works for every angle, not just acute ones, and $\\tan\\theta=\\sin\\theta/\\cos\\theta$ is the slope of the radius.","concept",T),
("What are $\\sin$ and $\\cos$ at $0$, $30^\\circ$, $45^\\circ$, $60^\\circ$ and $90^\\circ$?",D(r"\sin:\ 0,\ \tfrac12,\ \tfrac{\sqrt2}{2},\ \tfrac{\sqrt3}{2},\ 1")+D(r"\cos:\ 1,\ \tfrac{\sqrt3}{2},\ \tfrac{\sqrt2}{2},\ \tfrac12,\ 0")+"Sine counts up as $\\sqrt{0},\\sqrt1,\\sqrt2,\\sqrt3,\\sqrt4$ over 2; cosine counts down.","equation",T),
("Which functions are positive in each quadrant?","Quadrant I: all. II: $\\sin$. III: $\\tan$. IV: $\\cos$. (\"All Students Take Calculus\".) The magnitude comes from the reference angle, the acute angle to the $x$ axis.","concept",T),
("What are the Pythagorean identities?",D(r"\sin^2\theta+\cos^2\theta=1,\qquad1+\tan^2\theta=\sec^2\theta"),"equation",T),
("Which of $\\sin$, $\\cos$ and $\\tan$ are even, and which are odd?",D(r"\cos(-\theta)=\cos\theta,\qquad\sin(-\theta)=-\sin\theta,\qquad\tan(-\theta)=-\tan\theta"),"equation",T),
("How do you shift between $\\sin$ and $\\cos$?",D(r"\sin\theta=\cos(\theta-90^\circ),\qquad\cos(\theta+90^\circ)=-\sin\theta")+"Used constantly with phasors, which take cosine as the reference.","equation",T),
("How are $\\sin(180^\\circ-\\theta)$ and $\\cos(180^\\circ-\\theta)$ related to $\\sin\\theta$ and $\\cos\\theta$?",D(r"\sin(180^\circ-\theta)=\sin\theta,\qquad\cos(180^\circ-\theta)=-\cos\theta"),"equation",T),
("What are the angle-sum formulas?",D(r"\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b")+D(r"\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b"),"equation",T),
("What are the double-angle formulas?",D(r"\sin2\theta=2\sin\theta\cos\theta")+D(r"\cos2\theta=\cos^2\theta-\sin^2\theta=1-2\sin^2\theta=2\cos^2\theta-1"),"equation",T),
("What are the power-reduction (half-angle) formulas?",D(r"\cos^2\theta=\frac{1+\cos2\theta}{2},\qquad\sin^2\theta=\frac{1-\cos2\theta}{2}")+"Why instantaneous power oscillates at twice the signal frequency.","equation",T),
("What is the product-to-sum formula for two cosines?",D(r"\cos a\cos b=\tfrac12\big[\cos(a-b)+\cos(a+b)\big]")+"With $a=\\omega t$, $b=\\omega t-\\theta$, the average of $v\\,i$ is $\\tfrac12V_mI_m\\cos\\theta$.","equation",T),
("How do you combine $A\\cos x+B\\sin x$?",D(r"A\cos x+B\sin x=R\cos(x-\phi),\quad R=\sqrt{A^2+B^2},\quad\phi=\operatorname{atan2}(B,A)")+"The same as adding phasors $A$ and $-jB$.","equation",T),
("Why use $\\operatorname{atan2}(y,x)$ instead of $\\tan^{-1}(y/x)$?","$\\tan^{-1}$ only returns angles between $-90^\\circ$ and $90^\\circ$, so it cannot tell $(1,1)$ from $(-1,-1)$. $\\operatorname{atan2}$ uses the signs of $x$ and $y$ to put the angle in the right quadrant. For a phasor in quadrant II or III, add $180^\\circ$ to $\\tan^{-1}$.","concept",T),
("What are the output ranges of the inverse trig functions?",D(r"\sin^{-1}:[-90^\circ,90^\circ],\quad\cos^{-1}:[0^\circ,180^\circ],\quad\tan^{-1}:(-90^\circ,90^\circ)")+"Every equation like $\\sin x=0.5$ has a second solution the calculator does not show: $180^\\circ-30^\\circ$.","equation",T),
("What does the law of cosines say?",D(r"c^2=a^2+b^2-2ab\cos C")+"For any triangle; $C$ is the angle opposite side $c$. With $C=90^\\circ$ it is Pythagoras.","equation",T),
("What does the law of sines say?",D(r"\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}"),"equation",T),
("What is the area of a triangle from two sides and the angle between them?",D(r"A=\tfrac12ab\sin C"),"equation",T),
("What does Euler's formula say?",D(r"e^{j\theta}=\cos\theta+j\sin\theta")+"The point $e^{j\\theta}$ sits on the unit circle in the complex plane at angle $\\theta$: its real part is $\\cos\\theta$ and its imaginary part is $\\sin\\theta$.","equation",T),
("How do you write $\\cos\\theta$ and $\\sin\\theta$ with complex exponentials?",D(r"\cos\theta=\frac{e^{j\theta}+e^{-j\theta}}{2},\qquad\sin\theta=\frac{e^{j\theta}-e^{-j\theta}}{2j}")+"Add or subtract $e^{j\\theta}$ and $e^{-j\\theta}$; the imaginary or real parts cancel.","equation",T),
("What is Euler's identity, and what is $e^{j\\theta}$ at the quarter turns?",D(r"e^{j\pi}=-1,\qquad e^{j\pi/2}=j,\qquad e^{-j\pi/2}=-j,\qquad e^{j2\pi}=1")+"Multiplying by $j$ rotates a phasor by $+90^\\circ$.","equation",T),
("What are the magnitude and conjugate of $e^{j\\theta}$?",D(r"|e^{j\theta}|=1,\qquad\left(e^{j\theta}\right)^*=e^{-j\theta}"),"equation",T),
("How do you multiply and divide numbers in exponential form?",D(r"Ae^{j\alpha}\cdot Be^{j\beta}=ABe^{j(\alpha+\beta)},\qquad\frac{Ae^{j\alpha}}{Be^{j\beta}}=\frac{A}{B}e^{j(\alpha-\beta)}")+"Magnitudes multiply and angles add.","equation",T),
("What does De Moivre's theorem say?",D(r"\left(\cos\theta+j\sin\theta\right)^n=e^{jn\theta}=\cos n\theta+j\sin n\theta"),"equation",T),
("How do you get the angle-sum formulas from Euler's formula?",D(r"e^{j(a+b)}=e^{ja}e^{jb}=(\cos a+j\sin a)(\cos b+j\sin b)")+"Expand and match real and imaginary parts: $\\cos(a+b)=\\cos a\\cos b-\\sin a\\sin b$ and $\\sin(a+b)=\\sin a\\cos b+\\cos a\\sin b$.","concept",T),
("Why does $\\cos\\omega t=\\mathrm{Re}\\{e^{j\\omega t}\\}$ matter?","It is the basis of phasors. A sinusoid is the real part of a rotating complex number, so $d/dt$ becomes multiplication by $j\\omega$ and differential equations become algebra.","concept",T),
("How are the hyperbolic functions defined?",D(r"\cosh x=\frac{e^x+e^{-x}}{2},\quad\sinh x=\frac{e^x-e^{-x}}{2},\quad\tanh x=\frac{\sinh x}{\cosh x}")+"They appear in lossy lines, where $\\tan\\beta\\ell$ becomes $\\tanh\\gamma\\ell$.","equation",T),
("What is the distance between two points in 3D?",D(r"d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2+(z_2-z_1)^2}")+"Pythagoras twice. It is the magnitude of the vector $\\mathbf{R}_{12}$.","equation",T),
("What are the arc length and sector area of a circle?",D(r"s=r\theta,\qquad A=\tfrac12r^2\theta")+"With $\\theta$ in radians. A full circle gives $2\\pi r$ and $\\pi r^2$.","equation",T),
("What are the surface area and volume of a sphere?",D(r"A=4\pi r^2,\qquad V=\tfrac43\pi r^3")+"Note $dV/dr=A$: a sphere is built from thin shells.","equation",T),
("What are the side area and volume of a cylinder?",D(r"A_{\text{side}}=2\pi rh,\qquad V=\pi r^2h")+"The side area is the Gaussian surface around a line charge.","equation",T),
("What is the cross-section area of a coaxial cable's dielectric?",D(r"A=\pi\left(b^2-a^2\right)")+"Inner conductor radius $a$, outer radius $b$.","equation",T),
("What is a solid angle?",D(r"\Omega=\frac{A}{R^2}\ \text{steradians}")+"The 3D version of a radian: the area a cone cuts from a sphere, divided by $R^2$. A whole sphere is $4\\pi\\ \\text{sr}$.","equation",T),
("How do you convert cylindrical and spherical coordinates to Cartesian?",D(r"x=\rho\cos\phi,\quad y=\rho\sin\phi")+D(r"x=R\sin\theta\cos\phi,\quad y=R\sin\theta\sin\phi,\quad z=R\cos\theta")+"$\\theta$ is measured from the $+z$ axis, $\\phi$ from $+x$ in the $xy$ plane.","equation",T),
("What do a triangle's angles add to, and when are two triangles similar?","The angles add to $180^\\circ$. Triangles with the same angles are similar: their sides are in the same ratios, which is why $\\sin\\theta$ depends only on $\\theta$.","concept",T),
("What are the equation and area of an ellipse with semi-axes $a$ and $b$?",D(r"\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\qquad A=\pi ab")+"The shape traced by an elliptically polarized field.","equation",T),
]

G=[
("Radian","\\text{rad}","","The angle that cuts an arc equal to the radius; $2\\pi$ rad is a full turn.","unitcircle",T),
("Unit circle","","","The circle of radius 1. The point at angle $\\theta$ on it is $(\\cos\\theta,\\sin\\theta)$.","unitcircle",T),
("Reference angle","","","The acute angle between the terminal side and the $x$ axis. It sets the magnitude of the trig values.","unitcircle",T),
("Hypotenuse","","","The side opposite the right angle; the longest side of a right triangle.","triangle",T),
("Law of cosines","","","$c^2=a^2+b^2-2ab\\cos C$, for any triangle.","triangle",T),
("Law of sines","","","$a/\\sin A=b/\\sin B=c/\\sin C$, for any triangle.","triangle",T),
("atan2","\\operatorname{atan2}(y,x)","","The angle of the point $(x,y)$ in the correct quadrant, from $-180^\\circ$ to $180^\\circ$.","unitcircle",T),
("Phase shift","\\phi","","The angle that slides a sinusoid along the time axis: $\\cos(\\omega t+\\phi)$ leads $\\cos\\omega t$ by $\\phi$.","unitcircle",T),
("Arc length","s","m","$s=r\\theta$ for an angle $\\theta$ in radians.",None,T),
("Solid angle","\\Omega","sr","Area cut from a sphere by a cone, divided by $R^2$. A full sphere is $4\\pi$ sr.",None,T),
("Steradian","\\text{sr}","","The unit of solid angle.",None,T),
("Hyperbolic functions","\\cosh,\\ \\sinh,\\ \\tanh","","Exponential cousins of the trig functions: $\\cosh x=\\tfrac12(e^x+e^{-x})$.",None,T),
("Similar triangles","","","Triangles with equal angles; their sides are proportional.","triangle",T),
("Euler's formula","e^{j\\theta}","","Writes a point on the unit circle in the complex plane as a complex exponential.","unitcircle",T),
("Complex exponential","Ae^{j\\theta}","","A complex number written as a magnitude $A$ and an angle $\\theta$; the exponential form of polar form.","unitcircle",T),
("De Moivre's theorem","","","Raising $e^{j\\theta}$ to the $n$th power multiplies its angle by $n$.",None,T),
("Complementary angles","","","Two angles adding to $90^\\circ$. $\\sin\\theta=\\cos(90^\\circ-\\theta)$.","unitcircle",T),
]

P=[]
def add(**k): k.setdefault("source","original"); k.setdefault("topics",T); P.append(k)

r1=rad(135); d1=deg(2.5)
add(difficulty=1,title="Degrees and radians",
 prompt="Convert $135^\\circ$ to radians and $2.5\\ \\text{rad}$ to degrees.",
 hints=["Multiply by $\\pi/180$ to get radians and by $180/\\pi$ to get degrees."],
 steps=[D(f"135^\\circ\\cdot\\frac{{\\pi}}{{180}}=\\frac{{3\\pi}}{{4}}={tr(r1)}\\ \\text{{rad}}"),D(f"2.5\\cdot\\frac{{180}}{{\\pi}}={tr(d1)}^\\circ")],
 answers=[{"label":"135^\\circ","value":f"3\\pi/4={tr(r1)}\\ \\text{{rad}}"},{"label":"2.5\\ \\text{rad}","value":f"{tr(d1)}^\\circ"}],widget="unitcircle")

same(S(rad(210)),-0.5); same(Co(rad(300)),0.5); same(Ta(rad(135)),-1)
add(difficulty=1,title="Exact values from the unit circle",
 prompt="Without a calculator, find $\\sin210^\\circ$, $\\cos300^\\circ$ and $\\tan135^\\circ$.",
 hints=["Find each reference angle, then the sign from the quadrant."],
 steps=["$210^\\circ$ is in quadrant III with reference angle $30^\\circ$; sine is negative there: $\\sin210^\\circ=-\\tfrac12$.","$300^\\circ$ is in quadrant IV with reference angle $60^\\circ$; cosine is positive: $\\cos300^\\circ=\\tfrac12$.","$135^\\circ$ is in quadrant II with reference angle $45^\\circ$; tangent is negative: $\\tan135^\\circ=-1$."],
 answers=[{"label":"\\sin210^\\circ","value":"-\\tfrac12"},{"label":"\\cos300^\\circ","value":"\\tfrac12"},{"label":"\\tan135^\\circ","value":"-1"}],widget="unitcircle")

h,th=5.0,30; op=h*S(rad(th)); ad=h*Co(rad(th))
add(difficulty=1,title="A right triangle",
 prompt="A $5\\ \\text{m}$ ramp rises at $30^\\circ$. How high does it climb, and how far does it run horizontally?",
 hints=["The ramp is the hypotenuse. Height is opposite the angle; run is adjacent."],
 steps=[D(f"h=5\\sin30^\\circ={tr(op)}\\ \\text{{m}},\\qquad d=5\\cos30^\\circ={tr(ad)}\\ \\text{{m}}"),f"Check: ${tr(op)}^2+{tr(ad)}^2=25$."],
 answers=[{"label":"\\text{height}","value":f"{tr(op)}\\ \\text{{m}}"},{"label":"\\text{run}","value":f"{tr(ad)}\\ \\text{{m}}"}],widget="triangle")
same(op**2+ad**2,25)

a,b,Cg=5.0,7.0,60; c=math.sqrt(a*a+b*b-2*a*b*Co(rad(Cg))); A=deg(math.asin(a*S(rad(Cg))/c)); B=180-Cg-A
same(c,math.sqrt(39))
add(difficulty=2,title="Law of cosines",
 prompt="Two sides of a triangle are $a=5$ and $b=7$ with $C=60^\\circ$ between them. Find side $c$ and the other two angles.",
 hints=["Law of cosines for $c$, then law of sines for the angle opposite the shorter side (that one is surely acute)."],
 steps=[D(f"c^2=25+49-2(5)(7)\\cos60^\\circ=39,\\qquad c={tr(c)}"),D(f"\\sin A=\\frac{{5\\sin60^\\circ}}{{{tr(c)}}}\\ \\Rightarrow\\ A={tr(A)}^\\circ"),D(f"B=180^\\circ-60^\\circ-{tr(A)}^\\circ={tr(B)}^\\circ")],
 answers=[{"label":"c","value":f"\\sqrt{{39}}={tr(c)}"},{"label":"A","value":f"{tr(A)}^\\circ"},{"label":"B","value":f"{tr(B)}^\\circ"}],widget="triangle")
same(b/S(rad(B)),c/S(rad(Cg)),1e-9)

A2,B2,a2=40,75,10.0; C2=180-A2-B2; b2=a2*S(rad(B2))/S(rad(A2)); c2=a2*S(rad(C2))/S(rad(A2))
add(difficulty=1,title="Law of sines",
 prompt="A triangle has $A=40^\\circ$, $B=75^\\circ$ and $a=10$. Find $C$, $b$ and $c$.",
 hints=["The angles add to $180^\\circ$. Then $b=a\\sin B/\\sin A$."],
 steps=[D(f"C=180^\\circ-40^\\circ-75^\\circ={C2}^\\circ"),D(f"b=\\frac{{10\\sin75^\\circ}}{{\\sin40^\\circ}}={tr(b2)},\\qquad c=\\frac{{10\\sin{C2}^\\circ}}{{\\sin40^\\circ}}={tr(c2)}")],
 answers=[{"label":"C","value":f"{C2}^\\circ"},{"label":"b","value":tr(b2)},{"label":"c","value":tr(c2)}],widget="triangle")
same(c2**2,a2**2+b2**2-2*a2*b2*Co(rad(C2)),1e-9)

R=math.hypot(3,4); ph=deg(math.atan2(4,3))
add(difficulty=2,title="Combining a cosine and a sine",
 prompt="Write $v(t)=3\\cos\\omega t+4\\sin\\omega t$ as a single cosine $R\\cos(\\omega t-\\phi)$.",
 hints=["Expand $R\\cos(\\omega t-\\phi)=R\\cos\\phi\\cos\\omega t+R\\sin\\phi\\sin\\omega t$ and match terms.","Or with phasors: $3$ and $4\\sin\\omega t\\to-4j$."],
 steps=[D(r"R\cos\phi=3,\qquad R\sin\phi=4"),D(f"R=\\sqrt{{3^2+4^2}}=5,\\qquad\\phi=\\tan^{{-1}}\\frac43={tr(ph)}^\\circ"),D(f"v(t)=5\\cos(\\omega t-{tr(ph)}^\\circ)"),"Phasor check: $3-4j=5\\angle-53.1^\\circ$."],
 answers=[{"label":"R","value":"5"},{"label":"\\phi","value":f"{tr(ph)}^\\circ"}],widget="unitcircle",topics=["trig","phasors"])

Vm,Im,thv=10.0,2.0,rad(30); Pav=0.5*Vm*Im*Co(thv)
same(quad(lambda t:Vm*Co(2*math.pi*t)*Im*Co(2*math.pi*t-thv),0,1),Pav,1e-8)
add(difficulty=2,title="Average power from a product-to-sum identity",
 prompt="A load has $v(t)=10\\cos\\omega t\\ \\text{V}$ and $i(t)=2\\cos(\\omega t-30^\\circ)\\ \\text{A}$. Use $\\cos a\\cos b=\\tfrac12[\\cos(a-b)+\\cos(a+b)]$ to find the average power.",
 hints=["The $\\cos(a+b)$ term oscillates at $2\\omega$ and averages to zero."],
 steps=[D(r"p(t)=20\cos\omega t\cos(\omega t-30^\circ)=10\big[\cos30^\circ+\cos(2\omega t-30^\circ)\big]"),D(f"P_{{\\mathrm{{av}}}}=10\\cos30^\\circ={tr(Pav)}\\ \\text{{W}}")],
 answers=[{"label":"P_{\\mathrm{av}}","value":f"{tr(Pav)}\\ \\text{{W}}"}],widget=None,topics=["trig","phasors"])

x1,x2=math.asin(0.5),math.pi-math.asin(0.5)
for x in (x1,x2): same(S(x),0.5)
add(difficulty=1,title="Both solutions of a sine equation",
 prompt="Solve $\\sin x=0.5$ for $0\\le x<2\\pi$.",
 hints=["The calculator gives one answer. Sine is also positive in quadrant II."],
 steps=[D(r"x_1=\sin^{-1}0.5=\frac{\pi}{6}"),D(r"x_2=\pi-\frac{\pi}{6}=\frac{5\pi}{6}")],
 answers=[{"label":"x","value":f"\\pi/6={tr(x1)},\\ 5\\pi/6={tr(x2)}"}],widget="unitcircle")

ang=deg(math.atan2(-4,-3)); naive=deg(math.atan(4/3))
add(difficulty=2,title="The quadrant trap",
 prompt="Find the angle of the complex number $z=-3-j4$. Why does $\\tan^{-1}(-4/-3)$ give the wrong answer?",
 hints=["Sketch the point. Which quadrant is it in?"],
 steps=[f"$\\tan^{{-1}}(4/3)={tr(naive)}^\\circ$ points into quadrant I, but $(-3,-4)$ is in quadrant III.",D(f"\\angle z={tr(naive)}^\\circ-180^\\circ={tr(ang)}^\\circ\\quad(\\text{{or }}{tr(ang+360)}^\\circ)"),"That is what $\\operatorname{atan2}(-4,-3)$ returns."],
 answers=[{"label":"\\angle z","value":f"{tr(ang)}^\\circ"}],widget="unitcircle",topics=["trig","phasors"])

rr,tt=0.10,1.2; s_=rr*tt; As=0.5*rr*rr*tt
add(difficulty=1,title="Arc length and sector area",
 prompt="A sector of a circle of radius $10\\ \\text{cm}$ spans $1.2\\ \\text{rad}$. Find its arc length and area.",
 hints=["$s=r\\theta$ and $A=\\tfrac12r^2\\theta$ with $\\theta$ in radians."],
 steps=[D(f"s=(10)(1.2)={tr(s_*100)}\\ \\text{{cm}}"),D(f"A=\\tfrac12(10)^2(1.2)={tr(As*1e4)}\\ \\text{{cm}}^2")],
 answers=[{"label":"s","value":f"{tr(s_*100)}\\ \\text{{cm}}"},{"label":"A","value":f"{tr(As*1e4)}\\ \\text{{cm}}^2"}],widget=None)

a_,b_=1.0,3.5; Ac=math.pi*(b_**2-a_**2)
add(difficulty=1,title="Coax cross-section",
 prompt="A coaxial cable has inner radius $a=1\\ \\text{mm}$ and outer radius $b=3.5\\ \\text{mm}$. What is the cross-section area of the dielectric between them?",
 hints=["Big circle minus small circle."],
 steps=[D(f"A=\\pi\\left(b^2-a^2\\right)=\\pi(12.25-1)={tr(Ac)}\\ \\text{{mm}}^2")],
 answers=[{"label":"A","value":f"{tr(Ac)}\\ \\text{{mm}}^2"}],widget=None,topics=["trig","conductors"])

rs=0.05; As_=4*math.pi*rs**2; Vs=4/3*math.pi*rs**3
add(difficulty=1,title="Sphere area and volume",
 prompt="A sphere has radius $5\\ \\text{cm}$. Find its surface area and volume, and check that $dV/dr$ equals the area.",
 hints=["$A=4\\pi r^2$, $V=\\tfrac43\\pi r^3$."],
 steps=[D(f"A=4\\pi(5)^2={tr(As_*1e4)}\\ \\text{{cm}}^2"),D(f"V=\\tfrac43\\pi(5)^3={tr(Vs*1e6)}\\ \\text{{cm}}^3"),D(r"\frac{dV}{dr}=\frac{d}{dr}\tfrac43\pi r^3=4\pi r^2=A")],
 answers=[{"label":"A","value":f"{tr(As_*1e4)}\\ \\text{{cm}}^2"},{"label":"V","value":f"{tr(Vs*1e6)}\\ \\text{{cm}}^3"}],widget=None,topics=["trig","electrostatics"])

Ad,Rd=1.0,10.0; Om=Ad/Rd**2; frac=Om/(4*math.pi)
add(difficulty=2,title="Solid angle of a detector",
 prompt="A $1\\ \\text{m}^2$ antenna sits $10\\ \\text{m}$ from a source that radiates equally in all directions. What solid angle does it subtend, and what fraction of the power does it catch?",
 hints=["$\\Omega\\approx A/R^2$ when the area is small compared with $R^2$. A full sphere is $4\\pi$ sr."],
 steps=[D(f"\\Omega=\\frac{{1}}{{10^2}}={tr(Om)}\\ \\text{{sr}}"),D(f"\\frac{{\\Omega}}{{4\\pi}}={tsci(frac)}")],
 answers=[{"label":"\\Omega","value":f"{tr(Om)}\\ \\text{{sr}}"},{"label":"\\text{fraction}","value":tsci(frac)}],widget=None)

Rp,thp,php=2.0,60,30
xp,yp,zp=Rp*S(rad(thp))*Co(rad(php)),Rp*S(rad(thp))*S(rad(php)),Rp*Co(rad(thp))
same(math.sqrt(xp*xp+yp*yp+zp*zp),Rp)
add(difficulty=2,title="Spherical to Cartesian",
 prompt="Convert the point $(R,\\theta,\\phi)=(2,60^\\circ,30^\\circ)$ to Cartesian coordinates.",
 hints=["$x=R\\sin\\theta\\cos\\phi$, $y=R\\sin\\theta\\sin\\phi$, $z=R\\cos\\theta$."],
 steps=[D(f"x=2\\sin60^\\circ\\cos30^\\circ={tr(xp)},\\quad y=2\\sin60^\\circ\\sin30^\\circ={tr(yp)},\\quad z=2\\cos60^\\circ={tr(zp)}"),f"Check: $\\sqrt{{x^2+y^2+z^2}}=2$."],
 answers=[{"label":"(x,y,z)","value":f"({tr(xp)},\\ {tr(yp)},\\ {tr(zp)})"}],widget="coords",topics=["trig","vectors"])

P1,P2=(1,2,3),(4,6,3); dd=math.dist(P1,P2)
add(difficulty=1,title="Distance between two points",
 prompt="Find the distance from $P_1(1,2,3)$ to $P_2(4,6,3)$, and the unit vector pointing from $P_1$ to $P_2$.",
 hints=["Subtract coordinates, then use Pythagoras."],
 steps=[D(r"\mathbf{R}_{12}=(4-1,\ 6-2,\ 3-3)=(3,4,0)"),D(f"|\\mathbf{{R}}_{{12}}|=\\sqrt{{9+16}}={tr(dd)},\\qquad\\hat{{\\mathbf{{R}}}}=(0.6,\\ 0.8,\\ 0)")],
 answers=[{"label":"d","value":tr(dd)},{"label":"\\hat{\\mathbf{R}}","value":"(0.6,\\ 0.8,\\ 0)"}],widget=None,topics=["trig","vectors"])

At=0.5*6*8*S(rad(40))
add(difficulty=1,title="Triangle area from two sides",
 prompt="Find the area of a triangle with sides $6$ and $8$ and an angle of $40^\\circ$ between them.",
 hints=["$A=\\tfrac12ab\\sin C$."],
 steps=[D(f"A=\\tfrac12(6)(8)\\sin40^\\circ={tr(At)}")],
 answers=[{"label":"A","value":tr(At)}],widget="triangle")

add(difficulty=2,title="Why power pulses at twice the frequency",
 prompt="A current $i(t)=I_m\\cos\\omega t$ flows through a resistor $R$. Use a half-angle identity to write $p(t)=i^2R$ as a constant plus a sinusoid. At what frequency does the power oscillate?",
 hints=["$\\cos^2\\theta=\\tfrac12(1+\\cos2\\theta)$."],
 steps=[D(r"p(t)=I_m^2R\cos^2\omega t=\frac{I_m^2R}{2}+\frac{I_m^2R}{2}\cos2\omega t"),"The power swings at $2\\omega$, between $0$ and $I_m^2R$, around its average $\\tfrac12I_m^2R$."],
 answers=[{"label":"P_{\\mathrm{av}}","value":r"\tfrac12I_m^2R"},{"label":"\\text{frequency}","value":r"2\omega"}],widget="unitcircle")

import cmath
z=cmath.exp(1j*math.pi/3); same(z.real,0.5); same(z.imag,math.sqrt(3)/2)
add(difficulty=1,title="Evaluating e to the j theta",
 prompt="Write $e^{j\\pi/3}$, $e^{-j\\pi/2}$ and $e^{j3\\pi/4}$ in rectangular form $x+jy$.",
 hints=["$e^{j\\theta}=\\cos\\theta+j\\sin\\theta$. Use the unit-circle values."],
 steps=[D(r"e^{j\pi/3}=\cos60^\circ+j\sin60^\circ=\tfrac12+j\tfrac{\sqrt3}{2}"),D(r"e^{-j\pi/2}=\cos(-90^\circ)+j\sin(-90^\circ)=-j"),D(r"e^{j3\pi/4}=\cos135^\circ+j\sin135^\circ=-\tfrac{\sqrt2}{2}+j\tfrac{\sqrt2}{2}")],
 answers=[{"label":"e^{j\\pi/3}","value":f"\\tfrac12+j\\tfrac{{\\sqrt3}}{{2}}={tr(z.real)}+j{tr(z.imag)}"},{"label":"e^{-j\\pi/2}","value":"-j"},{"label":"e^{j3\\pi/4}","value":f"{tr(cmath.exp(3j*math.pi/4).real)}+j{tr(cmath.exp(3j*math.pi/4).imag)}"}],widget="unitcircle")
same(cmath.exp(-1j*math.pi/2).imag,-1)

w1=2*cmath.exp(1j*math.radians(30)); w2=4*cmath.exp(1j*math.radians(45)); pr_=w1*w2; qu=w2/w1
same(abs(pr_),8); same(math.degrees(cmath.phase(pr_)),75); same(abs(qu),2); same(math.degrees(cmath.phase(qu)),15)
add(difficulty=1,title="Multiplying in exponential form",
 prompt="With $z_1=2e^{j30^\\circ}$ and $z_2=4e^{j45^\\circ}$, find $z_1z_2$ and $z_2/z_1$, then write $z_1z_2$ in rectangular form.",
 hints=["Multiply magnitudes and add angles; divide magnitudes and subtract angles."],
 steps=[D(r"z_1z_2=(2)(4)e^{j(30^\circ+45^\circ)}=8e^{j75^\circ}"),D(r"\frac{z_2}{z_1}=\frac42e^{j(45^\circ-30^\circ)}=2e^{j15^\circ}"),D(f"8e^{{j75^\\circ}}=8\\cos75^\\circ+j8\\sin75^\\circ={tc(pr_)}")],
 answers=[{"label":"z_1z_2","value":f"8e^{{j75^\\circ}}={tc(pr_)}"},{"label":"z_2/z_1","value":"2e^{j15^\\circ}"}],widget=None,topics=["trig","phasors"])

for a in (0.3,1.1,2.5):
    same(Co(3*a),4*Co(a)**3-3*Co(a)); same(S(3*a),3*S(a)-4*S(a)**3)
add(difficulty=2,title="Triple-angle formulas from De Moivre",
 prompt="Use $(\\cos\\theta+j\\sin\\theta)^3=\\cos3\\theta+j\\sin3\\theta$ to find $\\cos3\\theta$ and $\\sin3\\theta$ in terms of $\\cos\\theta$ and $\\sin\\theta$.",
 hints=["Expand the cube with the binomial theorem, using $j^2=-1$ and $j^3=-j$.","Match real parts and imaginary parts, then use $\\sin^2\\theta=1-\\cos^2\\theta$."],
 steps=[D(r"(c+js)^3=c^3+3c^2(js)+3c(js)^2+(js)^3=\left(c^3-3cs^2\right)+j\left(3c^2s-s^3\right)"),D(r"\cos3\theta=\cos^3\theta-3\cos\theta\sin^2\theta=4\cos^3\theta-3\cos\theta"),D(r"\sin3\theta=3\cos^2\theta\sin\theta-\sin^3\theta=3\sin\theta-4\sin^3\theta")],
 answers=[{"label":"\\cos3\\theta","value":r"4\cos^3\theta-3\cos\theta"},{"label":"\\sin3\\theta","value":r"3\sin\theta-4\sin^3\theta"}],widget=None)

for a in (0.4,1.3,2.9): same(Co(a)**2,(1+Co(2*a))/2)
add(difficulty=2,title="A power-reduction formula from Euler",
 prompt="Use $\\cos\\theta=\\tfrac12\\left(e^{j\\theta}+e^{-j\\theta}\\right)$ to show that $\\cos^2\\theta=\\tfrac12(1+\\cos2\\theta)$.",
 hints=["Square the sum. The cross term is $2e^{j\\theta}e^{-j\\theta}=2$."],
 steps=[D(r"\cos^2\theta=\frac14\left(e^{j2\theta}+2+e^{-j2\theta}\right)"),D(r"=\frac12+\frac12\cdot\frac{e^{j2\theta}+e^{-j2\theta}}{2}=\frac12\left(1+\cos2\theta\right)")],
 answers=[{"label":"\\cos^2\\theta","value":r"\tfrac12(1+\cos2\theta)"}],widget=None)

write_unit("trig-geometry-review","Trigonometry and geometry review",C,G,P)
