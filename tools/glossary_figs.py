# Small SVG diagrams for glossary terms. Colours come from the page's CSS variables through
# classes (k = foreground, u = muted, b/m/g/y = trace colours), so they follow light and dark mode.
import math
W,H=260,150

class Fig:
    def __init__(s,w=W,h=H): s.w,s.h,s.o=w,h,[]
    def line(s,x1,y1,x2,y2,c="k",w=1.6,dash=None):
        s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="s{c}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>')
    def path(s,d,c="k",w=1.6,fill=None,dash=None,op=None):
        f=f' class="s{c}{" f"+fill if fill else ""}"' ; s.o.append(f'<path d="{d}"{f} stroke-width="{w}"{"" if fill else " fill=\"none\""}{f" stroke-dasharray=\"{dash}\"" if dash else ""}{f" fill-opacity=\"{op}\"" if op else ""}/>')
    def poly(s,pts,c="k",w=1.6,fill=None,op=None,close=True,dash=None):
        d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+(" Z" if close else ""); s.path(d,c,w,fill,dash,op)
    def circle(s,x,y,r,c="k",w=1.6,fill=None,op=None,dash=None):
        s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" class="s{c}{" f"+fill if fill else ""}" stroke-width="{w}"{"" if fill else " fill=\"none\""}{f" fill-opacity=\"{op}\"" if op else ""}{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>')
    def dot(s,x,y,c="k",r=3.5): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="f{c}"/>')
    def ellipse(s,x,y,rx,ry,c="k",w=1.6,dash=None,rot=0):
        s.o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" class="s{c}" stroke-width="{w}" fill="none"{f" stroke-dasharray=\"{dash}\"" if dash else ""}{f" transform=\"rotate({rot} {x:.1f} {y:.1f})\"" if rot else ""}/>')
    def arrow(s,x1,y1,x2,y2,c="k",w=1.8,head=7):
        a=math.atan2(y2-y1,x2-x1); bx,by=x2-head*0.8*math.cos(a),y2-head*0.8*math.sin(a)
        s.line(x1,y1,bx,by,c,w)
        p=[(x2,y2),(x2-head*math.cos(a-0.4),y2-head*math.sin(a-0.4)),(x2-head*math.cos(a+0.4),y2-head*math.sin(a+0.4))]
        s.o.append(f'<path d="M{p[0][0]:.1f},{p[0][1]:.1f} L{p[1][0]:.1f},{p[1][1]:.1f} L{p[2][0]:.1f},{p[2][1]:.1f} Z" class="f{c}"/>')
    def text(s,x,y,t,c="k",size=13,anchor="middle",it=True,bold=False):
        t=t.replace("&","&amp;").replace("<","&lt;")
        import re
        t=re.sub(r"_\{([^}]*)\}|_([A-Za-z0-9]+)",lambda m:f'<tspan baseline-shift="sub" font-size="72%">{m.group(1) or m.group(2)}</tspan>',t)
        t=re.sub(r"\^\{([^}]*)\}",lambda m:f'<tspan baseline-shift="super" font-size="72%">{m.group(1)}</tspan>',t)
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" class="t{c}{" ti" if it else ""}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle"{" font-weight=\"600\"" if bold else ""}>{t}</text>')
    def arc(s,cx,cy,r,a0,a1,c="k",w=1.6,arrow_end=False):
        # angles in degrees, counterclockwise on screen (y up)
        n=max(4,int(abs(a1-a0)/4)); pts=[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy-r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
        s.poly(pts,c,w,close=False)
        if arrow_end: s.arrow(*pts[-2],*pts[-1],c,w,6)
    def svg(s,label): return f'<svg viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{label}">'+"".join(s.o)+"</svg>"

def P(cx,cy,r,deg): return cx+r*math.cos(math.radians(deg)),cy-r*math.sin(math.radians(deg))
def wave(f,x0,x1,n=120): return [(x0+(x1-x0)*i/n,f(x0+(x1-x0)*i/n)) for i in range(n+1)]
# oblique 3D projection: x toward the viewer-left, y right, z up
def proj(o,sc=1.0):
    ox,oy=o
    return lambda x,y,z:(ox+sc*(y-0.55*x),oy-sc*(z-0.38*x))
def axes3(f,pr,L=60,lab=("x","y","z")):
    for v,t in zip(((L*1.1,0,0),(0,L*1.5,0),(0,0,L)),lab):
        a=pr(0,0,0);b=pr(*v);f.arrow(*a,*b,"u",1.2,6);f.text(b[0]+(-8 if t==lab[0] else 8 if t==lab[1] else 0),b[1]+(6 if t==lab[0] else 0 if t==lab[1] else -8),t,"u",12)

F={}
def fig(name,label):
    def deco(fn): F[name]=(fn,label); return fn
    return deco

@fig("radian","An arc equal in length to the radius subtends one radian")
def _(f):
    cx,cy,r=50,120,90
    f.line(cx,cy,cx+r,cy); f.line(cx,cy,*P(cx,cy,r,57.3))
    f.arc(cx,cy,r,0,57.3,"b",3); f.arc(cx,cy,22,0,57.3,"y",1.6)
    f.text(*P(cx,cy,36,28),"θ","y"); f.text(cx+r/2,cy+12,"r"); f.text(*P(cx,cy,r/2-8,75),"r")
    f.text(*P(cx,cy,r+14,28),"s","b"); f.text(212,50,"s = rθ","k",14,it=False); f.text(212,74,"s = r gives","u",11,it=False); f.text(212,88,"θ = 1 rad","u",11,it=False)

@fig("unitcircle","Unit circle with the point (cos θ, sin θ)")
def _(f):
    cx,cy,r=95,75,58
    f.line(cx-r-14,cy,cx+r+14,cy,"u",1); f.line(cx,cy-r-10,cx,cy+r+10,"u",1); f.circle(cx,cy,r,"u",1.2)
    x,y=P(cx,cy,r,40); f.line(cx,cy,x,y,"k",1.8); f.line(cx,cy,x,cy,"b",3.5); f.line(x,cy,x,y,"m",3.5); f.dot(x,y)
    f.arc(cx,cy,16,0,40,"y"); f.text(*P(cx,cy,26,20),"θ","y"); f.text(*P(cx,cy,r/2,52),"1")
    f.text((cx+x)/2,cy+11,"cos θ","b",12); f.text(x+6,(cy+y)/2,"sin θ","m",12,"start")
    f.text(x+8,y-10,"(cos θ, sin θ)","k",12,"start");

@fig("refangle","An angle in quadrant II and its reference angle")
def _(f):
    cx,cy,r=130,85,55
    f.line(cx-r-20,cy,cx+r+20,cy,"u",1); f.line(cx,cy-r-10,cx,cy+r-10,"u",1)
    x,y=P(cx,cy,r,145); f.line(cx,cy,x,y,"k",1.8); f.dot(x,y)
    f.arc(cx,cy,16,0,145,"u",1.4,True); f.text(*P(cx,cy,28,70),"θ = 145°","u",12)
    f.arc(cx,cy,34,145,180,"y",3); f.text(*P(cx,cy,50,165),"35°","y",12)
    f.text(cx-r-5,cy-r+12,"II","u",12,it=False); f.text(cx+r,cy-r+12,"I","u",12,it=False); f.text(cx-r-5,cy+40,"III","u",12,it=False); f.text(cx+r,cy+40,"IV","u",12,it=False)

@fig("righttri","Right triangle with hypotenuse, opposite and adjacent sides")
def _(f):
    A=(20,120);B=(170,120);C=(170,30)
    f.poly([A,B,C]); f.poly([(160,120),(160,110),(170,110)],"k",1.2,close=False)
    f.arc(*A,28,0,math.degrees(math.atan2(90,150)),"y"); f.text(A[0]+40,A[1]-9,"θ","y")
    f.text(80,62,"hypotenuse c","k",12,"end",it=False); f.text(95,134,"adjacent b","b",12,it=False); f.text(176,75,"opposite a","m",12,"start",it=False)
    f.line(*B,*C,"m",3); f.line(*A,*B,"b",3)

@fig("triangle","General triangle with sides a, b, c opposite angles A, B, C")
def _(f):
    A=(30,125);B=(230,125);C=(90,30)
    f.poly([A,B,C],"k",1.8)
    f.text(A[0]-8,A[1]+6,"A","k",14); f.text(B[0]+8,B[1]+6,"B","k",14); f.text(C[0],C[1]-12,"C","k",14)
    f.text(170,72,"a","m",14); f.text(48,74,"b","b",14); f.text(130,138,"c","g",14)
    f.line(*B,*C,"m",2.5); f.line(*A,*C,"b",2.5); f.line(*A,*B,"g",2.5)

@fig("atan2","Two points in opposite quadrants give the same y/x")
def _(f):
    cx,cy=130,72
    f.line(50,cy,210,cy,"u",1); f.line(cx,12,cx,132,"u",1)
    f.arrow(cx,cy,cx+54,cy-36,"b"); f.arrow(cx,cy,cx-54,cy+36,"m")
    f.text(cx+58,cy-44,"(3, 2)","b",12,"start",it=False); f.text(cx+58,cy-28,"33.7°","b",12,"start",it=False)
    f.text(cx-58,cy+30,"(−3, −2)","m",12,"end",it=False); f.text(cx-58,cy+46,"−146.3°","m",12,"end",it=False)
    f.text(cx,146,"tan⁻¹(y/x) gives 33.7° for both","u",11,it=False)

@fig("phaseshift","cos(ωt) and a copy shifted left by φ")
def _(f):
    x0,x1,y0,A=20,245,75,45
    f.line(x0,y0,x1,y0,"u",1)
    f.poly(wave(lambda x:y0-A*math.cos((x-40)/180*2*math.pi*1.5),x0,x1),"u",1.8,close=False)
    f.poly(wave(lambda x:y0-A*math.cos((x-40+35)/180*2*math.pi*1.5),x0,x1),"b",2.2,close=False)
    f.arrow(40,y0-A-6,40-35,y0-A-6,"y",1.6,6); f.text(22,y0-A-16,"φ/ω","y",12)
    f.text(200,140,"cos(ωt + φ) leads cos ωt","b",11,it=False)

@fig("solidangle","A cone from the centre cuts area A from a sphere of radius R")
def _(f):
    cx,cy,r=100,80,62
    f.circle(cx,cy,r,"u",1.2); f.ellipse(cx,cy,r,14,"u",1,"3 3")
    p1,p2=P(cx,cy,r,60),P(cx,cy,r,25)
    f.line(cx,cy,*p1,"k",1.4); f.line(cx,cy,*p2,"k",1.4)
    f.path(f"M{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 0 1 {p2[0]:.1f},{p2[1]:.1f} Q{(p1[0]+p2[0])/2-4:.1f},{(p1[1]+p2[1])/2+12:.1f} {p1[0]:.1f},{p1[1]:.1f} Z","b",1.6,"b",None,0.35)
    f.text(p1[0]+18,p1[1]+4,"A","b",14); f.text(cx-8,cy+16,"R"); f.dot(cx,cy,"k",2.5)
    f.text(215,60,"Ω = A / R²","k",14,it=False); f.text(215,84,"sphere: 4π sr","u",12,it=False)

@fig("similar","Two similar triangles with proportional sides")
def _(f):
    f.poly([(20,120),(100,120),(100,72)],"b",1.8); f.poly([(120,130),(240,130),(240,58)],"m",1.8)
    f.text(60,132,"b"); f.text(108,96,"a"); f.text(180,142,"b′"); f.text(248,94,"a′")
    f.arc(20,120,18,0,31,"y"); f.arc(120,130,18,0,31,"y")

@fig("tangent","A curve with its tangent line at x₀")
def _(f):
    g=lambda x:120-0.004*(x-20)**2*0.9
    f.line(20,130,245,130,"u",1); f.line(20,130,20,10,"u",1)
    f.poly(wave(g,20,240),"y",2.4,close=False)
    x0=140;y0=g(x0);m=-0.0072*(x0-20)*0.9*0+(-2*0.004*0.9*(x0-20))
    f.line(x0-70,y0-70*m,x0+70,y0+70*m,"b",2); f.dot(x0,y0,"b")
    f.text(x0+20,y0+30,"slope = f′(x₀)","b",12,it=False); f.text(x0,140,"x₀","k",12); f.line(x0,130,x0,y0,"u",1,"3 3")

@fig("area","Shaded area under f from a to b")
def _(f):
    g=lambda x:110-50*math.sin((x-20)/220*math.pi)
    f.line(20,120,245,120,"u",1)
    pts=[(70,120)]+wave(g,70,200)+[(200,120)]; f.poly(pts,"g",1,"g",0.3)
    f.poly(wave(g,20,240),"y",2.4,close=False)
    f.text(70,132,"a"); f.text(200,132,"b"); f.text(135,95,"∫ f dx","g",13,it=False)

@fig("riemann","Rectangles approximating the area under a curve")
def _(f):
    g=lambda x:110-50*math.sin((x-20)/220*math.pi)
    f.line(20,120,245,120,"u",1)
    n=8;a,b=50,220;dx=(b-a)/n
    for i in range(n):
        y=g(a+(i+0.5)*dx); f.poly([(a+i*dx,120),(a+i*dx,y),(a+(i+1)*dx,y),(a+(i+1)*dx,120)],"m",1.2,"m",0.18)
    f.poly(wave(g,20,240),"y",2.4,close=False); f.text(a+dx/2,132,"Δx","m",12)

@fig("family","The antiderivatives F(x)+C are vertical shifts of one curve")
def _(f):
    for k,c in zip(range(-2,3),["u","u","y","u","u"]):
        f.poly(wave(lambda x:80-22*k-25*math.sin((x-20)/50),20,240),c,2.4 if c=="y" else 1.2,close=False)
    f.text(245,20,"+C","u",12,"end",it=False)

@fig("gradient","Contours of a hill with the gradient pointing uphill")
def _(f):
    cx,cy=120,78
    for i,r in enumerate([16,32,48,64]): f.ellipse(cx,cy,r*1.4,r*0.9,"b" if i<2 else "u",1.2)
    x,y=cx+40,cy+38; f.arrow(x,y,x-20,y-20,"y",2.4); f.dot(x,y,"k",3)
    f.text(x+10,y-14,"∇f","y",14,"start"); f.text(cx,cy,"high","u",11,it=False); f.text(225,140,"low","u",11,it=False)

@fig("unitvec","A vector and its unit vector")
def _(f):
    f.arrow(40,120,210,40,"b",2.4); f.arrow(40,120,40+0.32*170,120-0.32*80,"y",3.2)
    f.text(140,60,"A","b",15,bold=True); f.text(80,118,"â = A/|A|","y",13)

@fig("posvec","Position vector from the origin to a point")
def _(f):
    pr=proj((110,110)); axes3(f,pr,70)
    p=(40,60,40); a=pr(0,0,0); b=pr(*p); f.arrow(*a,*b,"b",2.2); f.dot(*b,"y")
    f.line(*b,*pr(p[0],p[1],0),"u",1,"3 3"); f.line(*pr(p[0],p[1],0),*a,"u",1,"3 3")
    f.text(b[0]-18,b[1]-6,"R","b",15,bold=True); f.text(b[0]+8,b[1]-8,"(x, y, z)","k",12,"start")

@fig("distvec","Distance vector from point 1 to point 2")
def _(f):
    O=(30,130);P1=(80,60);P2=(210,90)
    f.arrow(*O,*P1,"u",1.4); f.arrow(*O,*P2,"u",1.4); f.arrow(*P1,*P2,"b",2.4)
    f.dot(*P1);f.dot(*P2); f.text(P1[0]-10,P1[1]-10,"P₁"); f.text(P2[0]+10,P2[1]-10,"P₂")
    f.text(45,90,"R₁","u",13); f.text(130,122,"R₂","u",13); f.text(145,62,"R₁₂ = R₂ − R₁","b",13)

@fig("dot","Projection of A onto B")
def _(f):
    O=(30,120);B=(230,120);A=(150,40)
    f.arrow(*O,*B,"b",2.2); f.arrow(*O,*A,"m",2.2); f.line(*A,A[0],120,"u",1,"3 3")
    f.line(*O,A[0],120,"y",4); f.arc(*O,26,0,33.7,"k",1.2); f.text(66,108,"θ","k",13)
    f.text(140,32,"A","m",15,bold=True); f.text(235,108,"B","b",15,bold=True,anchor="end"); f.text(90,134,"|A| cos θ","y",12)

@fig("cross","A × B is perpendicular to both, by the right-hand rule")
def _(f):
    pr=proj((95,100))
    o=pr(0,0,0); a=pr(60,0,0); b=pr(0,90,0); c=pr(0,0,75)
    f.poly([o,a,pr(60,90,0),b],"u",1,"u",0.12)
    f.arrow(*o,*a,"b",2.2); f.arrow(*o,*b,"m",2.2); f.arrow(*o,*c,"g",2.4)
    f.text(a[0]-10,a[1]+6,"A","b",15,bold=True); f.text(b[0]+10,b[1],"B","m",15,bold=True); f.text(c[0]+30,c[1]+4,"A × B","g",14)
    f.arc(o[0],o[1],22,-25,0,"k",1.2); f.text(205,40,"|A × B| = |A||B| sin θ","u",11,it=False)

@fig("cart","Cartesian unit vectors at a point")
def _(f):
    pr=proj((80,110)); axes3(f,pr,60)
    p=pr(30,70,40); f.dot(*p,"y")
    for v,c,t in (((25,0,0),"b","x̂"),((0,38,0),"m","ŷ"),((0,0,30),"g","ẑ")):
        q=pr(30+v[0],70+v[1],40+v[2]); f.arrow(*p,*q,c,2.2); f.text(q[0]+(8 if t!="x̂" else -8),q[1]+(4 if t!="ẑ" else -8),t,c,14,it=False)

@fig("cyl","Cylindrical coordinates r, φ, z")
def _(f):
    pr=proj((90,115)); axes3(f,pr,62)
    r,ph,z=55,math.radians(55),45; x,y=r*math.cos(ph),r*math.sin(ph)
    pts=[pr(r*math.cos(t),r*math.sin(t),z) for t in [i*2*math.pi/60 for i in range(61)]]; f.poly(pts,"u",1,dash="3 3")
    o=pr(0,0,0);b=pr(x,y,0);p=pr(x,y,z); f.line(*o,*b,"b",2.2); f.line(*b,*p,"g",2.2); f.line(*pr(0,0,z),*p,"u",1,"3 3"); f.dot(*p,"y")
    f.text((o[0]+b[0])/2+4,(o[1]+b[1])/2+12,"r","b",14); f.text(p[0]+10,(b[1]+p[1])/2,"z","g",14)
    arc=[pr(16*math.cos(t),16*math.sin(t),0) for t in [ph*i/20 for i in range(21)]]; f.poly(arc,"m",1.6,close=False); f.text(arc[10][0]-4,arc[10][1]+12,"φ","m",14)

@fig("sph","Spherical coordinates R, θ, φ")
def _(f):
    pr=proj((95,105)); axes3(f,pr,62)
    R,th,ph=70,math.radians(45),math.radians(55)
    x,y,z=R*math.sin(th)*math.cos(ph),R*math.sin(th)*math.sin(ph),R*math.cos(th)
    o=pr(0,0,0);p=pr(x,y,z);b=pr(x,y,0); f.line(*o,*p,"b",2.2); f.line(*o,*b,"u",1,"3 3"); f.line(*b,*p,"u",1,"3 3"); f.dot(*p,"y")
    f.text((o[0]+p[0])/2-8,(o[1]+p[1])/2-6,"R","b",14)
    a1=[pr(*(20*math.sin(t)*math.cos(ph),20*math.sin(t)*math.sin(ph),20*math.cos(t))) for t in [th*i/20 for i in range(21)]]; f.poly(a1,"g",1.6,close=False); f.text(a1[10][0]+8,a1[10][1]-6,"θ","g",14)
    a2=[pr(16*math.cos(t),16*math.sin(t),0) for t in [ph*i/20 for i in range(21)]]; f.poly(a2,"m",1.6,close=False); f.text(a2[10][0]-4,a2[10][1]+12,"φ","m",14)

@fig("dvol","Cylindrical volume element with sides dr, r dφ and dz")
def _(f):
    pr=proj((60,98),1.0)
    r0,dr,p0,dp,z0,dz=80,55,math.radians(30),math.radians(45),0,55
    def P3(r,p,z): return pr(r*math.cos(p),r*math.sin(p),z)
    for z in (z0,z0+dz):
        for r in (r0,r0+dr): f.poly([P3(r,p0+dp*i/20,z) for i in range(21)],"k",1.4,close=False)
        for p in (p0,p0+dp): f.line(*P3(r0,p,z),*P3(r0+dr,p,z),"k",1.4)
    for r in (r0,r0+dr):
        for p in (p0,p0+dp): f.line(*P3(r,p,z0),*P3(r,p,z0+dz),"k",1.4)
    f.line(*P3(r0,p0,z0),*P3(r0+dr,p0,z0),"b",3); f.poly([P3(r0,p0+dp*i/20,z0) for i in range(21)],"m",3,close=False); f.line(*P3(r0,p0,z0),*P3(r0,p0,z0+dz),"g",3)
    a=P3(r0+dr/2,p0,z0); f.text(a[0]-2,a[1]+12,"dr","b",13); a=P3(r0-6,p0+dp/2,z0); f.text(a[0]-16,a[1]+4,"r dφ","m",13); a=P3(r0,p0,z0+dz/2); f.text(a[0]-14,a[1],"dz","g",13)
    f.text(200,20,"dv = r dr dφ dz","k",12,it=False)

@fig("flux","Field lines crossing a closed surface")
def _(f):
    cx,cy=130,75; f.ellipse(cx,cy,60,45,"b",1.8)
    for a in range(0,360,45):
        x1,y1=cx+30*math.cos(math.radians(a)),cy-22*math.sin(math.radians(a)); x2,y2=cx+95*math.cos(math.radians(a)),cy-70*math.sin(math.radians(a)); f.arrow(x1,y1,x2,y2,"y",1.6)
    f.dot(cx,cy,"m",4); f.text(cx+70,cy+58,"S","b",14); f.text(cx+8,cy+8,"ρ","m",13)

@fig("div","Positive divergence: more flux leaves than enters")
def _(f):
    cx,cy=130,75; f.poly([(cx-35,cy-35),(cx+35,cy-35),(cx+35,cy+35),(cx-35,cy+35)],"u",1.2,dash="4 3")
    for a in range(0,360,30):
        x1,y1=cx+12*math.cos(math.radians(a)),cy-12*math.sin(math.radians(a)); x2,y2=cx+65*math.cos(math.radians(a)),cy-60*math.sin(math.radians(a)); f.arrow(x1,y1,x2,y2,"b",1.6)
    f.text(225,140,"∇·A > 0","k",12,it=False)

@fig("curl","A vortex field circulating around an axis out of the page")
def _(f):
    cx,cy=120,75
    for r in (24,44,64):
        n=6 if r<30 else 8 if r<50 else 10
        for i in range(n):
            a=360*i/n+(15 if r==44 else 0); t0,t1=a,a+360/n*0.55
            f.arc(cx,cy,r,t0,t1,"b",1.5,True)
    f.circle(cx,cy,7,"m",1.8); f.dot(cx,cy,"m",2.4); f.text(20,140,"∇×A out of page","m",11,"start",it=False)
    f.text(240,140,"counterclockwise","u",11,"end",it=False)

@fig("stokes","A surface with its boundary curve, oriented by the right-hand rule")
def _(f):
    cx,cy=125,90; f.path(f"M{cx-80},{cy} Q{cx-60},{cy-90} {cx},{cy-80} Q{cx+70},{cy-90} {cx+80},{cy}","u",1.2,"u",None,0.15)
    f.ellipse(cx,cy,80,20,"b",2); f.arrow(cx+10,cy+20,cx-10,cy+20,"b",2); f.arrow(cx+20,cy-62,cx+30,cy-86,"g",2)
    f.text(cx+36,cy-82,"ds","g",13,"start"); f.text(cx+86,cy+4,"C","b",14,"start"); f.text(cx-40,cy-50,"S","u",14)

@fig("wavelength","A sine wave with one wavelength marked")
def _(f):
    y0,A=80,45; f.line(10,y0,250,y0,"u",1)
    f.poly(wave(lambda x:y0-A*math.cos((x-40)/100*2*math.pi),10,250),"y",2.4,close=False)
    f.line(40,y0-A-6,40,y0-A-16,"b",1.2); f.line(140,y0-A-6,140,y0-A-16,"b",1.2); f.arrow(90,y0-A-11,140,y0-A-11,"b",1.4,6); f.arrow(90,y0-A-11,40,y0-A-11,"b",1.4,6)
    f.text(90,y0-A-24+30,"λ","b",15); f.text(245,y0+14,"z","u",12)

@fig("travel","A wave at two instants, moving toward +z")
def _(f):
    y0,A=80,40; f.line(10,y0,250,y0,"u",1)
    f.poly(wave(lambda x:y0-A*math.cos((x-40)/100*2*math.pi),10,250),"u",1.6,close=False)
    f.poly(wave(lambda x:y0-A*math.cos((x-70)/100*2*math.pi),10,250),"y",2.4,close=False)
    f.arrow(40,y0-A-8,70,y0-A-8,"m",1.8,6); f.text(55,y0-A-20,"u_{p}Δt","m",12)
    f.text(160,142,"t = 0 (grey) and t = Δt","u",11,it=False)

@fig("polar","A complex number as a magnitude and an angle")
def _(f):
    cx,cy=60,120; f.line(20,cy,240,cy,"u",1); f.line(cx,140,cx,10,"u",1)
    x,y=P(cx,cy,140,35); f.arrow(cx,cy,x,y,"b",2.4); f.line(x,y,x,cy,"u",1,"3 3"); f.line(x,y,cx,y,"u",1,"3 3")
    f.arc(cx,cy,30,0,35,"y"); f.text(*P(cx,cy,44,17),"θ","y"); f.text(*P(cx,cy,78,48),"|z|","b",13)
    f.text(x,cy+12,"Re","u",11); f.text(cx-12,y,"Im","u",11); f.text(x+6,y-8,"z = |z|e^{jθ}","k",12,"end")

@fig("coulomb","Two like charges repel along the line joining them")
def _(f):
    a,b=(80,75),(180,75); f.line(*a,*b,"u",1,"3 3")
    f.circle(*a,12,"m",1.6,"m",0.3); f.circle(*b,12,"m",1.6,"m",0.3); f.text(*a,"q₁","k",12); f.text(*b,"q₂","k",12)
    f.arrow(b[0]+14,75,b[0]+60,75,"b",2.2); f.arrow(a[0]-14,75,a[0]-60,75,"b",2.2)
    f.text(130,63,"R₁₂","u",13); f.text(222,62,"F₂₁","b",13); f.text(38,62,"F₁₂","b",13)

@fig("radial","Radial field of a positive point charge")
def _(f):
    cx,cy=130,75
    for a in range(0,360,30): f.arrow(cx+16*math.cos(math.radians(a)),cy-16*math.sin(math.radians(a)),cx+62*math.cos(math.radians(a)),cy-62*math.sin(math.radians(a)),"b",1.5,6)
    f.circle(cx,cy,10,"m",1.6,"m",0.35); f.text(cx,cy,"+Q","k",10,it=False)

@fig("gauss","A spherical Gaussian surface around a point charge")
def _(f):
    cx,cy=130,75; f.circle(cx,cy,48,"g",1.8,dash="5 4"); f.ellipse(cx,cy,48,12,"g",1,"3 3")
    for a in range(0,360,45): f.arrow(cx+50*math.cos(math.radians(a)),cy-50*math.sin(math.radians(a)),cx+70*math.cos(math.radians(a)),cy-70*math.sin(math.radians(a)),"b",1.8,6)
    f.circle(cx,cy,8,"m",1.6,"m",0.4); f.line(cx,cy,cx+34,cy-34,"u",1); f.text(cx+12,cy-24,"R","k",12); f.text(cx+58,cy+46,"S","g",14); f.text(cx+86,cy-6,"D","b",14,"start",bold=True)

@fig("equip","Equipotential circles crossed at right angles by field lines")
def _(f):
    cx,cy=130,75
    for r in (22,40,58): f.circle(cx,cy,r,"g",1.4,dash="4 3")
    for a in range(0,360,45): f.arrow(cx+10*math.cos(math.radians(a)),cy-10*math.sin(math.radians(a)),cx+72*math.cos(math.radians(a)),cy-72*math.sin(math.radians(a)),"b",1.3,6)
    f.circle(cx,cy,6,"m",1.6,"m",0.4); f.text(222,140,"V = const","g",11,it=False)

@fig("dipolefield","Field lines of an electric dipole")
def _(f):
    a,b=(100,75),(160,75)
    for k in (0.5,1,1.7,2.8):
        for sgn in (1,-1):
            pts=[]
            for i in range(61):
                t=math.pi*i/60; r=k*30*math.sin(t)**2
                pts.append((130+r*math.cos(t)*1.9*-1+0,75-sgn*r*math.sin(t)*1.5))
            f.poly([(130+(x-130),y) for x,y in pts],"b",1.2,close=False)
    f.line(30,75,230,75,"b",1.2)
    f.circle(*b,9,"m",1.6,"m",0.4); f.text(*b,"+","k",12,it=False); f.circle(*a,9,"u",1.6,"u",0.4); f.text(*a,"−","k",12,it=False)
    f.arrow(112,98,148,98,"y",2); f.text(130,110,"p","y",13,bold=True)

@fig("image","A charge above a grounded plane and its image")
def _(f):
    y0=80; f.line(20,y0,240,y0,"k",2.4)
    for x in range(25,240,14): f.line(x,y0,x-8,y0+8,"u",1)
    f.circle(130,35,10,"m",1.6,"m",0.4); f.text(130,35,"+Q","k",10,it=False)
    f.circle(130,125,10,"u",1.6,"u",0.25,"3 2"); f.text(130,125,"−Q","k",10,it=False)
    f.line(140,35,140,y0,"u",1,"3 3"); f.text(148,57,"h","k",12,"start"); f.line(140,y0,140,125,"u",1,"3 3"); f.text(148,103,"h","u",12,"start")
    f.text(225,70,"V = 0","k",11,it=False); f.text(210,125,"image","u",11,it=False)

@fig("capacitor","Parallel-plate capacitor with a uniform field between the plates")
def _(f):
    f.line(50,35,210,35,"m",4); f.line(50,115,210,115,"b",4)
    for x in range(65,210,24): f.arrow(x,40,x,110,"y",1.4,6)
    f.text(225,35,"+Q","m",12,it=False); f.text(225,115,"−Q","b",12,it=False); f.text(36,75,"d","k",13); f.line(42,35,42,115,"u",1)
    f.text(130,140,"C = εA/d","k",12,it=False)

@fig("capdiel","A dielectric between capacitor plates, with polarized molecules")
def _(f):
    f.poly([(50,38),(210,38),(210,112),(50,112)],"g",1,"g",0.15)
    f.line(50,35,210,35,"m",4); f.line(50,115,210,115,"b",4)
    for x in range(70,200,30):
        for y in (58,92): f.ellipse(x,y,6,11,"u",1.2); f.text(x,y-6,"+","m",9,it=False); f.text(x,y+6,"−","b",9,it=False)
    f.text(130,140,"ε = εᵣε₀","k",12,it=False)

@fig("ebound","Tangential E is continuous across a boundary")
def _(f):
    f.poly([(20,75),(240,75),(240,145),(20,145)],"g",0.5,"g",0.1); f.line(20,75,240,75,"k",2); f.text(232,60,"ε₁","k",13); f.text(232,92,"ε₂","k",13)
    o=(90,75); f.arrow(*o,150,20,"b",2.2); f.arrow(*o,150,125,"m",2.2); f.line(*o,150,75,"y",3.5)
    f.line(150,20,150,75,"u",1,"3 3"); f.line(150,125,150,75,"u",1,"3 3")
    f.text(158,22,"E₁","b",13,"start"); f.text(158,126,"E₂","m",13,"start"); f.text(110,66,"Eₜ","y",13)
    f.text(60,138,"E₁ₜ = E₂ₜ","y",12,it=False)

@fig("bar","A uniform bar of length ℓ and cross-section A carrying current")
def _(f):
    pr=proj((40,110))
    def box(x0,x1,c,op):
        for face in ([(x0,0,0),(x0,170,0),(x0,170,35),(x0,0,35)],):
            f.poly([pr(*p) for p in face],c,1.4,c,op)
    f.poly([pr(30,0,0),pr(30,170,0),pr(30,170,35),pr(30,0,35)],"u",1.4,"u",0.12)
    f.poly([pr(30,0,35),pr(30,170,35),pr(0,170,35),pr(0,0,35)],"u",1.4,"u",0.06)
    f.poly([pr(30,170,0),pr(0,170,0),pr(0,170,35),pr(30,170,35)],"b",1.4,"b",0.25)
    for z in (10,25): f.arrow(*pr(15,20,z),*pr(15,70,z),"y",1.8,6)
    f.text(*pr(30,85,-10),"ℓ","k",14); a=pr(15,175,17); f.text(a[0]+16,a[1],"A","b",14); f.text(*pr(0,45,48),"J, I","y",12)

@fig("lorentz","Force on a moving charge is perpendicular to u and B")
def _(f):
    pr=proj((90,105)); o=pr(0,0,0)
    u=pr(0,100,0); B=pr(60,0,0); F_=pr(0,0,75)
    f.arrow(*o,*u,"b",2.2); f.arrow(*o,*B,"m",2.2); f.arrow(*o,*F_,"g",2.4); f.dot(*o,"k",4)
    f.text(u[0]+6,u[1]+12,"u","b",15,bold=True); f.text(B[0]-6,B[1]+12,"B","m",15,bold=True); f.text(F_[0]+50,F_[1]+6,"F = qu × B","g",13)

@fig("biot","A current element and the field it makes at a point")
def _(f):
    f.line(60,140,60,10,"k",2.4); f.arrow(60,110,60,70,"b",2.4); f.text(46,90,"I dl","b",12,"end")
    f.dot(200,50,"k"); f.line(60,90,200,50,"u",1.2,"4 3"); f.text(130,58,"R","k",13)
    f.text(200,72,"dH out of page","g",11,it=False); f.circle(200,50,7,"g",1.6); f.dot(200,50,"g",2.2)

@fig("amperian","Circular Amperian loop around a straight current")
def _(f):
    cx,cy=130,80; f.arrow(cx,140,cx,15,"b",2.4); f.text(cx+8,20,"I","b",14,"start")
    f.ellipse(cx,cy,70,20,"g",1.8); f.arrow(cx-10,cy+20,cx+12,cy+20,"g",2,7); f.arrow(cx+10,cy-20,cx-12,cy-20,"g",2,7)
    f.text(cx+80,cy,"H","g",14,"start",bold=True); f.text(cx-10,cy-6,"r","u",12,"end")

@fig("bflux","Magnetic flux through an open surface")
def _(f):
    f.ellipse(130,85,70,20,"b",1.8); f.path("M60,85 Q130,40 200,85","u",1,"u",None,0.1)
    for x in range(85,190,25): f.arrow(x,135,x,25,"m",1.4,6)
    f.text(212,40,"B","m",14,bold=True); f.text(206,98,"S","b",14)

@fig("loop","A small current loop and its magnetic moment")
def _(f):
    f.ellipse(130,95,60,18,"b",2); f.arrow(150,113,120,113,"b",2,7); f.arrow(130,95,130,25,"y",2.4)
    f.text(140,28,"m = I A n̂","y",13,"start"); f.text(200,100,"I","b",13,"start"); f.text(100,95,"A","u",13)

@fig("solenoid","A solenoid with a uniform field inside")
def _(f):
    for x in range(50,216,14): f.ellipse(x,75,6,32,"b",1.6)
    f.arrow(40,75,230,75,"y",2.2); f.text(236,64,"H = nI","y",12,"end"); f.text(50,30,"N turns over length ℓ","u",11,"start",it=False)

@fig("toroid","A toroid: field inside the windings only")
def _(f):
    cx,cy=130,75; f.circle(cx,cy,62,"u",1.4); f.circle(cx,cy,34,"u",1.4)
    for a in range(0,360,20):
        t=math.radians(a); x1,y1=cx+30*math.cos(t),cy-30*math.sin(t); x2,y2=cx+66*math.cos(t),cy-66*math.sin(t); f.line(x1,y1,x2,y2,"b",1.4)
    f.arc(cx,cy,48,20,330,"y",2,True); f.text(cx,cy,"H = 0","u",11,it=False); f.text(cx+58,cy+62,"H = NI/(2πr)","y",11,it=False)

@fig("faraday","A loop with changing flux and the induced current that opposes it")
def _(f):
    f.ellipse(130,90,70,22,"b",2)
    for x in range(95,175,20): f.arrow(x,140,x,30,"m",1.4,6)
    f.arrow(140,112,112,112,"b",2,7); f.text(206,104,"I_{ind}","b",12,"start"); f.text(170,24,"B increasing","m",11,"start",it=False)
    f.text(20,20,"V_{emf} = −dΦ/dt","k",12,"start",it=False)

@fig("slidebar","A bar sliding on rails in a magnetic field")
def _(f):
    f.line(30,35,240,35,"k",2); f.line(30,115,240,115,"k",2); f.line(30,35,30,115,"k",2)
    f.line(160,30,160,120,"b",4); f.arrow(165,75,215,75,"y",2.2); f.text(220,75,"u","y",14,"start")
    for x in range(55,150,28):
        for y in (55,95): f.text(x,y,"×","m",14,it=False)
    f.text(60,128,"B into page","m",11,"start",it=False); f.text(150,75,"ℓ","b",14,"end")

@fig("dispcap","Conduction current in the wire, displacement current across the gap")
def _(f):
    f.line(20,75,110,75,"k",2); f.line(150,75,240,75,"k",2); f.line(110,35,110,115,"k",4); f.line(150,35,150,115,"k",4)
    f.arrow(40,65,90,65,"b",2); f.text(65,52,"I_c","b",12)
    for y in (50,75,100): f.arrow(115,y,145,y,"m",1.4,6)
    f.text(130,128,"I_d = ∫ ∂D/∂t · ds","m",11,it=False)

@fig("tem","A TEM plane wave: E, H and the direction of travel are mutually perpendicular")
def _(f):
    pr=proj((50,92),0.85); o=pr(0,0,0); f.line(*o,*pr(0,180,0),"u",1)
    pts=[pr(0,y,40*math.cos(y/180*4*math.pi)) for y in range(0,181,3)]; f.poly(pts,"b",2,close=False)
    pts=[pr(-50*math.cos(y/180*4*math.pi),y,0) for y in range(0,181,3)]; f.poly(pts,"m",2,close=False)
    f.arrow(*pr(0,185,0),*pr(0,215,0),"y",2.2); f.text(*pr(0,205,16),"k̂, S","y",12)
    f.text(*pr(0,0,52),"E","b",14); f.text(*pr(-62,0,-6),"H","m",14)

@fig("skin","Field decaying into a conductor, falling to 1/e at one skin depth")
def _(f):
    f.line(30,20,30,130,"k",2); f.poly([(30,20),(240,20),(240,130),(30,130)],"u",0.6,"u",0.08)
    f.poly(wave(lambda x:75-50*math.exp(-(x-30)/40)*math.cos((x-30)/40*1.0),30,240),"b",2,close=False)
    f.poly(wave(lambda x:75-50*math.exp(-(x-30)/40),30,240),"u",1,close=False,dash="3 3")
    f.line(70,20,70,130,"y",1.2,"4 3"); f.text(70,140,"δₛ","y",13); f.text(140,140,"depth into conductor","u",11,it=False)

def _pol(f,ax,ay,delta,rot_label=False):
    cx,cy=130,75; f.line(cx-75,cy,cx+75,cy,"u",1); f.line(cx,cy-65,cx,cy+65,"u",1); f.text(cx+78,cy+12,"x","u",12); f.text(cx+8,cy-62,"y","u",12,"start")
    pts=[(cx+ax*math.cos(t),cy-ay*math.cos(t+delta)) for t in [i*2*math.pi/90 for i in range(91)]]
    f.poly(pts,"y",2.4,close=False); t=0.6; f.arrow(cx,cy,cx+ax*math.cos(t),cy-ay*math.cos(t+delta),"b",2)
    if abs(math.sin(delta))>1e-6:
        a,b=pts[10],pts[13]; f.arrow(*a,*b,"y",2,7)
@fig("pol-lin","Linear polarization: the tip of E moves along a line")
def _(f): _pol(f,50,40,0)
@fig("pol-circ","Circular polarization: the tip of E traces a circle")
def _(f): _pol(f,50,50,math.pi/2)
@fig("pol-ell","Elliptical polarization with its rotation angle")
def _(f):
    _pol(f,60,40,math.radians(50)); cx,cy=130,75
    g=0.5*math.atan(math.tan(2*math.atan(40/60))*math.cos(math.radians(50))); x,y=cx+80*math.cos(g),cy-80*math.sin(g)
    f.line(cx-80*math.cos(g),cy+80*math.sin(g),x,y,"m",1,"4 3"); f.arc(cx,cy,30,0,math.degrees(g),"m"); f.text(cx+40,cy-8,"γ","m",13)

def _interface(f):
    f.poly([(20,75),(240,75),(240,145),(20,145)],"g",0.5,"g",0.12); f.line(20,75,240,75,"k",1.8); f.line(130,8,130,142,"u",1,"4 3")
    f.text(230,62,"n₁","k",12); f.text(230,90,"n₂","k",12)
@fig("snell","Incident, reflected and transmitted rays at a boundary")
def _(f):
    _interface(f); c=(130,75)
    f.arrow(60,15,129,74,"b",2); f.arrow(131,74,200,15,"m",2); f.arrow(c[0],c[1],170,142,"y",2)
    f.arc(*c,28,90,131,"b",1.2); f.text(115,40,"θᵢ","b",12); f.arc(*c,28,49,90,"m",1.2); f.text(146,40,"θᵣ","m",12)
    f.arc(*c,28,-90,-60,"y",1.2); f.text(146,114,"θₜ","y",12)
@fig("perp","Perpendicular polarization: E points out of the plane of incidence")
def _(f):
    _interface(f); f.arrow(60,15,128,73,"b",2)
    for x,y in ((80,32),(105,53)): f.circle(x,y,5,"m",1.4); f.dot(x,y,"m",1.8)
    f.text(60,40,"E ⊙","m",12,"end")
@fig("par","Parallel polarization: E lies in the plane of incidence")
def _(f):
    _interface(f); f.arrow(60,15,128,73,"b",2)
    for x,y in ((80,32),(105,53)): f.line(x-9,y+10.5,x+9,y-10.5,"m",2)
    f.text(60,40,"E","m",12,"end")
@fig("tir","Beyond the critical angle the ray is totally reflected")
def _(f):
    f.poly([(20,8),(240,8),(240,75),(20,75)],"g",0.5,"g",0.15); f.line(20,75,240,75,"k",1.8); f.line(130,8,130,142,"u",1,"4 3")
    f.text(230,20,"n₁","k",12); f.text(230,90,"n₂ < n₁","k",12,"end")
    f.arrow(40,30,129,74,"b",2); f.arrow(131,74,220,30,"m",2); f.arrow(130,75,205,73,"y",1.2,6)
    f.text(215,108,"θᵢ > θ_c","b",12,"end",it=False)
@fig("fibre","Light guided along a fibre core by total internal reflection")
def _(f):
    f.poly([(10,35),(250,35),(250,115),(10,115)],"u",1,"u",0.1); f.poly([(10,55),(250,55),(250,95),(10,95)],"g",1,"g",0.2)
    pts=[(10,75)]+[(30+40*i,55 if i%2==0 else 95) for i in range(6)]+[(250,75)]; f.poly(pts,"y",2,close=False)
    f.text(130,25,"cladding n_c","u",11,it=False); f.text(130,128,"core n_f > n_c","g",11,it=False)
@fig("normal","A wave at normal incidence splits into reflected and transmitted parts")
def _(f):
    f.poly([(130,10),(250,10),(250,140),(130,140)],"g",0.5,"g",0.12); f.line(130,10,130,140,"k",1.8)
    f.arrow(30,50,120,50,"b",2.2); f.arrow(120,85,40,85,"m",2.2); f.arrow(140,65,230,65,"y",2.2)
    f.text(75,38,"Eⁱ","b",13); f.text(80,100,"Eʳ = ΓEⁱ","m",12); f.text(185,52,"Eᵗ = τEⁱ","y",12); f.text(70,130,"η₁","k",13); f.text(195,130,"η₂","k",13)
@fig("arcoat","A quarter-wave antireflection coating")
def _(f):
    f.poly([(110,10),(150,10),(150,140),(110,140)],"m",0.8,"m",0.2); f.poly([(150,10),(250,10),(250,140),(150,140)],"g",0.5,"g",0.15)
    f.arrow(20,75,105,75,"b",2.2); f.text(60,62,"incident","b",11,it=False)
    f.text(130,128,"λ₂/4","m",12); f.text(60,128,"n₁","k",13); f.text(130,22,"n₂","m",13); f.text(200,128,"n₃","k",13)
    f.text(70,100,"n₂ = √(n₁n₃)","m",11,it=False)

def _line(f,x0=40,x1=220,y1=55,y2=95):
    f.line(x0,y1,x1,y1,"k",2); f.line(x0,y2,x1,y2,"k",2)
@fig("tline","A source driving a load through a transmission line")
def _(f):
    _line(f,60,200); f.circle(30,75,14,"k",1.6); f.text(30,75,"~","k",14,it=False); f.line(30,61,30,55,"k",2); f.line(30,55,60,55,"k",2); f.line(30,89,30,95,"k",2); f.line(30,95,60,95,"k",2)
    f.poly([(212,55),(212,62),(220,62),(220,88),(212,88),(212,95)],"k",1.8,close=False); f.line(200,55,212,55,"k",2); f.line(200,95,212,95,"k",2); f.text(232,75,"Z_L","k",12,"start")
    f.text(130,75,"Z₀, β","b",13); f.arrow(90,40,160,40,"b",1.6,6); f.text(125,30,"incident","b",11,it=False); f.arrow(160,112,90,112,"m",1.6,6); f.text(125,126,"reflected, Γ","m",11,it=False)
    f.text(130,145,"z = −ℓ … 0","u",11,it=False)
@fig("ladder","One lumped section: series R′Δz and L′Δz, shunt G′Δz and C′Δz")
def _(f):
    f.line(20,40,40,40,"k",1.6); f.poly([(40,40)]+[(46+6*i,34 if i%2==0 else 46) for i in range(6)]+[(82,40)],"m",1.6,close=False)
    f.path("M88,40 "+" ".join(f"a7,7 0 0 1 14,0" for _ in range(4)),"b",1.6); f.line(82,40,88,40,"k",1.6); f.line(144,40,240,40,"k",1.6)
    f.line(20,115,240,115,"k",1.6)
    f.line(170,40,170,62,"k",1.6); f.poly([(170,62)]+[(164 if i%2==0 else 176,66+5*i) for i in range(6)]+[(170,96)],"g",1.6,close=False); f.line(170,96,170,115,"k",1.6)
    f.line(215,40,215,72,"k",1.6); f.line(203,72,227,72,"y",2.4); f.line(203,80,227,80,"y",2.4); f.line(215,80,215,115,"k",1.6)
    f.text(61,22,"R′Δz","m",11,it=False); f.text(116,22,"L′Δz","b",11,it=False); f.text(160,80,"G′Δz","g",11,"end",it=False); f.text(232,92,"C′Δz","y",11,"end",it=False)
    f.text(130,135,"Δz","u",12)
@fig("standing","Standing-wave envelope with maxima and minima half a wavelength apart")
def _(f):
    f.line(20,120,240,120,"u",1); g=0.5
    f.poly(wave(lambda x:120-60*math.sqrt(1+g*g+2*g*math.cos((240-x)/100*2*math.pi)),20,240),"y",2.4,close=False)
    f.line(240,20,240,125,"k",2); f.text(240,135,"load","k",11,it=False)
    f.line(140,25,140,120,"u",1,"3 3"); f.line(240-0,25,240,120,"u",1,"3 3")
    f.arrow(190,32,140,32,"b",1.4,6); f.arrow(190,32,240,32,"b",1.4,6); f.text(190,22,"λ/2","b",12)
    f.text(70,40,"|V|max","m",11,it=False); f.text(90,112,"|V|min","m",11,it=False)
@fig("zin","Input impedance seen at the start of a line")
def _(f):
    _line(f,70,200); f.poly([(212,55),(212,62),(220,62),(220,88),(212,88),(212,95)],"k",1.8,close=False); f.line(200,55,212,55,"k",2); f.line(200,95,212,95,"k",2)
    f.text(232,75,"Z_L","k",12,"start"); f.arrow(55,75,72,75,"b",1.8,6); f.text(30,75,"Z_in","b",13); f.text(135,75,"Z₀","k",13)
    f.arrow(135,115,70,115,"u",1.2,6); f.arrow(135,115,200,115,"u",1.2,6); f.text(135,128,"ℓ","u",13)
@fig("qwt","A quarter-wave section between a line and a load")
def _(f):
    f.line(10,55,90,55,"k",2); f.line(10,95,90,95,"k",2); f.line(90,48,180,48,"m",2.6); f.line(90,102,180,102,"m",2.6)
    f.line(90,48,90,55,"k",2); f.line(90,95,90,102,"k",2); f.line(180,48,180,102,"k",0)
    f.poly([(180,48),(196,48),(196,62),(204,62),(204,88),(196,88),(196,102),(180,102)],"k",1.8,close=False)
    f.text(50,75,"Z₀","k",13); f.text(135,75,"Z₁","m",13); f.text(222,75,"R_L","k",12,"start"); f.text(135,120,"λ/4","m",12); f.text(135,140,"Z₁ = √(Z₀R_L)","m",11,it=False)
@fig("stubs","Short- and open-circuited stubs")
def _(f):
    for y0,c,t in ((30,"b","short: jZ₀ tan βℓ"),(95,"m","open: −jZ₀ cot βℓ")):
        f.line(20,y0,200,y0,"k",1.8); f.line(20,y0+24,200,y0+24,"k",1.8)
        if c=="b": f.line(200,y0,200,y0+24,"k",3)
        f.text(120,y0+12,t,c,11,it=False); f.arrow(26,y0+12,8,y0+12,c,1.4,5)
@fig("smith","Smith chart: circles of constant r and arcs of constant x")
def _(f):
    cx,cy,R=130,80,58; f.circle(cx,cy,R,"k",1.6); f.line(cx-R,cy,cx+R,cy,"u",1)
    for r in (0.5,1,2): rr=R/(1+r); f.circle(cx+R-rr,cy,rr,"b",1.1)
    for x in (0.5,1,2):
        rr=R/x
        for s in (1,-1):
            pts=[]
            for i in range(121):
                a=math.radians(90+180*i/120*s)
                px,py=cx+R+rr*math.cos(a)*s*0+rr*math.cos(math.radians(-90*s+180*i/120*s+180)) ,0
            # draw arc of the circle centred (cx+R, cy∓rr) clipped to the chart
            ccx,ccy=cx+R,cy-s*rr; pts=[]
            for i in range(361):
                a=2*math.pi*i/360; px,py=ccx+rr*math.cos(a),ccy+rr*math.sin(a)
                if (px-cx)**2+(py-cy)**2<=R*R+1: pts.append((px,py))
                elif pts: break
            if len(pts)>1: f.poly(pts,"m",1.1,close=False)
    f.dot(cx,cy,"y",3.5); f.text(cx,cy+12,"z = 1","y",10,it=False); f.arc(cx,cy,R+8,160,110,"g",1.6,True); f.text(cx-58,cy-62,"toward","g",10,"end",it=False); f.text(cx-58,cy-50,"generator","g",10,"end",it=False)
@fig("stubtuner","Single shunt-stub tuner a distance d from the load")
def _(f):
    _line(f,20,210); f.poly([(220,55),(220,62),(228,62),(228,88),(220,88),(220,95)],"k",1.8,close=False); f.line(210,55,220,55,"k",2); f.line(210,95,220,95,"k",2); f.text(236,75,"Z_L","k",12,"start")
    f.line(110,55,110,10,"m",2); f.line(124,55,124,10,"m",2); f.line(110,10,124,10,"m",3); f.text(130,26,"stub, ℓ","m",11,"start",it=False)
    f.arrow(165,118,117,118,"b",1.4,6); f.arrow(165,118,215,118,"b",1.4,6); f.text(165,132,"d","b",13); f.text(60,75,"Z₀","k",13)
@fig("bounce","Bounce diagram: waves zig-zag between the ends as time increases")
def _(f):
    f.line(50,20,50,140,"k",1.6); f.line(210,20,210,140,"k",1.6); f.text(50,12,"z = 0","u",10,it=False); f.text(210,12,"z = ℓ","u",10,it=False)
    ys=[24,52,80,108,136]; xs=[50,210]
    for i in range(4): f.arrow(xs[i%2],ys[i],xs[(i+1)%2],ys[i+1],["b","m","b","m"][i],1.8,6)
    for i,t in enumerate(["V₁⁺","Γ_L V₁⁺","Γ_g Γ_L V₁⁺"]): f.text(130+(16 if i%2==0 else -16),(ys[i]+ys[i+1])/2-8,t,["b","m","b"][i],11)
    f.text(30,ys[1],"T","u",11); f.text(30,ys[2],"2T","u",11); f.text(30,ys[3],"3T","u",11); f.text(240,135,"t ↓","u",11)

def build(name):
    fn,label=F[name]; f=Fig(); fn(f); return f.svg(label)
