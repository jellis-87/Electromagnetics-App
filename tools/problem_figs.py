# Setup diagrams for practice problems, keyed by problem id. Each one draws what the problem
# gives, labelled with the problem's own numbers, and marks the unknowns with "?" so the
# diagram never gives away an answer. build_web.py attaches them as figure "prob-<id>".
import math
from glossary_figs import Fig, P, proj, wave, axes3

PF={}
def pf(*ids):
    def deco(fn):
        for i in ids: PF[i]=fn
        return fn
    return deco

# ---------------- shared pieces ----------------
def load_box(f,x,yt,yb,label,c="k"):
    """A load across the two conductors at x."""
    m=(yt+yb)/2; f.line(x,yt,x+10,yt,c,2); f.line(x,yb,x+10,yb,c,2)
    f.poly([(x+10,yt),(x+10,m-14),(x+4,m-14),(x+4,m+14),(x+16,m+14),(x+16,m-14),(x+10,m-14)],c,1.6,close=False); f.line(x+10,m+14,x+10,yb,c,1.6)
    f.text(x+22,m,label,c,12,"start",it=False)
def source(f,x,yt,yb,vs=None,rs=None,step=False):
    m=(yt+yb)/2; f.circle(x,m,12,"k",1.6); f.text(x,m,"⎍" if step else "~","k",13,it=False)
    f.line(x,m-12,x,yt,"k",1.6); f.line(x,m+12,x,yb,"k",1.6)
    if vs: f.text(x-16,m,vs,"k",11,"end",it=False)
    if rs:
        f.line(x,yt,x+8,yt,"k",1.6); f.poly([(x+8,yt)]+[(x+11+4*i,yt-5 if i%2==0 else yt+5) for i in range(6)]+[(x+34,yt)],"k",1.4,close=False)
        f.line(x,yb,x+34,yb,"k",2); f.text(x+22,yt-14,rs,"k",11,it=False); return x+34
    return x
def line2(f,x0,x1,yt=55,yb=95,c="k",w=2): f.line(x0,yt,x1,yt,c,w); f.line(x0,yb,x1,yb,c,w)
def dim(f,x0,x1,y,label,c="u"):
    f.arrow((x0+x1)/2,y,x0,y,c,1.2,5); f.arrow((x0+x1)/2,y,x1,y,c,1.2,5); f.text((x0+x1)/2,y+12,label,c,12,it=False)
def vdim(f,x,y0,y1,label,c="u",anchor="start"):
    f.arrow(x,(y0+y1)/2,x,y0,c,1.2,5); f.arrow(x,(y0+y1)/2,x,y1,c,1.2,5); f.text(x+(6 if anchor=="start" else -6),(y0+y1)/2,label,c,12,anchor,it=False)
def charge(f,x,y,label,pos=True,r=10):
    f.circle(x,y,r,"m" if pos else "b",1.6,"m" if pos else "b",0.3); f.text(x,y+r+10,label,"k",11,it=False)
def tline(f,Z0,ZL,length=None,gen=None,zin=False,end=None,ask_zl=False,note=None):
    """Generator (optional), a line of impedance Z0 and length, and a load."""
    x0=24
    if gen: x0=source(f,22,55,95,gen[0],gen[1])
    line2(f,x0,200); f.text((x0+200)/2,75,Z0,"k",12,it=False)
    if end=="open": f.text(206,75,"open","k",11,"start",it=False)
    elif end=="short": f.line(200,55,200,95,"k",3); f.text(206,75,"short","k",11,"start",it=False)
    else: load_box(f,200,55,95,ZL)
    if length: dim(f,x0,200,118,length)
    if note: f.text((x0+200)/2,126,note,"k",11,it=False)
    if zin and gen: f.arrow(x0+30,40,x0+8,40,"b",1.6,6); f.text(x0+34,40,"Z_{in} = ?","b",11,"start",it=False); zin=False
    if zin: f.arrow(x0+26,40,x0+4,40,"b",1.6,6); f.line(x0+2,44,x0+2,52,"b",1); f.text(x0+30,40,"Z_{in} = ?","b",11,"start",it=False)

# ---------------- calculus ----------------
@pf("calculus-11")
def _(f):
    f.line(130,15,130,135,"b",3); f.text(140,20,"z = L","b",12,"start",it=False); f.text(140,130,"z = −L","b",12,"start",it=False); f.text(120,110,"ρ_{ℓ}","b",13,"end")
    f.dot(220,75); f.line(130,75,220,75,"u",1,"4 3"); f.text(175,84,"a","k",13); f.text(226,75,"P","k",13,"start"); f.text(122,75,"z = 0","u",10,"end",it=False)
    f.line(130,34,130,46,"y",6); f.line(130,40,220,75,"u",1,"2 3"); f.text(122,40,"dz at z","y",11,"end",it=False); f.text(180,48,"R","u",12)
@pf("calculus-13")
def _(f):
    cx,cy=110,75; f.circle(cx,cy,60,"b",1.6,"b",0.12); f.circle(cx,cy,34,"m",1.2); f.circle(cx,cy,40,"m",1.2)
    f.line(cx,cy,cx+46,cy+38.5,"k",1.2); f.text(cx+52,cy+52,"a = 10 cm","k",11,"start",it=False); f.text(cx-22,cy-44,"dr","m",12)
    f.text(240,50,"ρ_{s} = ρ C/m²","b",12,"end",it=False); f.text(240,72,"dA = 2πρ dρ","m",12,"end",it=False); f.text(240,94,"Q = ?","k",12,"end",it=False)
@pf("calculus-14","electrostatics-12")
def _(f,labels=None):
    f.line(50,35,210,35,"m",4); f.line(50,115,210,115,"b",4); f.poly([(50,38),(210,38),(210,112),(50,112)],"g",0.5,"g",0.12)
    vdim(f,38,35,115,"d","u","end"); f.text(130,22,"area A","k",12,it=False); f.text(130,75,"ε","g",14)
PF["calculus-14"]=lambda f:( _cap(f,"area A","gap d","ε","C = εA/d: d grows 1%"))
def _cap(f,area,gap,eps,note=None,vlabel=None):
    f.line(50,35,210,35,"m",4); f.line(50,115,210,115,"b",4); f.poly([(50,38),(210,38),(210,112),(50,112)],"g",0.5,"g",0.12)
    vdim(f,38,35,115,gap,"u","end"); f.text(130,22,area,"k",11,it=False); f.text(130,75,eps,"g",12,it=False)
    if vlabel: f.text(222,75,vlabel,"k",11,"start",it=False)
    if note: f.text(130,135,note,"u",11,it=False)
PF["electrostatics-12"]=lambda f:_cap(f,"A = 4 cm²","0.5 mm","ε_{r} = 4","C, Q, E, energy = ?","10 V")
PF["electrostatics-16"]=lambda f:_cap(f,"","d = ?","air: 3 MV/m","",None) or f.text(225,75,"1 kV","k",12,"start",it=False)
PF["time-varying-08"]=lambda f:_cap(f,"A = 1 cm²","1 mm","air","I_{d} = ?") or f.text(222,75,"v(t)","k",12,"start",it=False)
@pf("electrostatics-15")
def _(f):
    _cap(f,"","2 mm","no charge")
    f.text(210,22,"z = 2 mm, V = 12 V","m",11,"end",it=False); f.text(210,130,"z = 0, V = 0","b",11,"end",it=False); f.text(130,95,"V(z) = ?","k",12,it=False)

# ---------------- conductors ----------------
def wire(f,length,diam,extra=None,label="",c="u"):
    f.ellipse(40,75,10,22,"k",1.6); f.line(40,53,210,53,"k",1.6); f.line(40,97,210,97,"k",1.6); f.path("M210,53 A10,22 0 0 1 210,97","k",1.6)
    f.poly([(40,53),(210,53),(210,97),(40,97)],c,0.1,c,0.12)
    if length: dim(f,40,210,118,length)
    f.line(24,53,24,97,"k",1); f.text(18,75,diam,"k",11,"end",it=False)
    if extra: f.arrow(90,75,160,75,"y",2.2); f.text(125,64,extra,"y",12,it=False)
    if label: f.text(130,30,label,"k",11,it=False)
PF["conductors-01"]=lambda f:wire(f,"ℓ = 100 m","1 mm","","copper, σ = 5.8×10⁷ S/m   R = ?")
PF["conductors-02"]=lambda f:wire(f,"1 km: voltage drop = ?","2 mm","I = 2 A","aluminium, σ = 3.5×10⁷ S/m   J, E = ?")
PF["conductors-03"]=lambda f:wire(f,"","","I = 1 A","copper, A = 1 mm²   drift speed = ?")
PF["conductors-09"]=lambda f:wire(f,"","","I = 10 A","R = 0.5 Ω   P = ?")
@pf("conductors-08")
def _(f):
    for x0,name,c in ((30,"copper","y"),(140,"seawater","b")):
        f.poly([(x0,30),(x0+90,30),(x0+90,60),(x0,60)],c,1.4,c,0.2); f.text(x0+45,45,name,"k",11,it=False)
    dim(f,30,120,78,"1 m"); dim(f,140,230,78,"1 m"); f.text(130,112,"cross-section 1 cm² each","u",11,it=False); f.text(130,132,"R = ?","k",12,it=False)
@pf("conductors-04")
def _(f):
    cx,cy=70,75; f.circle(cx,cy,48,"k",1.6)
    for r in range(4,48,6): f.circle(cx,cy,r,"y",1,"y",0.06)
    f.line(cx,cy,cx+48,cy,"k",1.2); f.text(cx,cy+62,"a = 1 mm","k",11,it=False)
    f.line(140,120,240,120,"u",1); f.line(140,120,140,20,"u",1); f.line(140,30,230,120,"y",2.2); f.text(146,26,"J_{0}","y",12,"start"); f.text(232,132,"ρ = a","u",11,"end",it=False); f.text(190,60,"J(ρ)","y",12,it=False)
def coax(f,a,b,inner="",outer="",pts=(),fill="g",note="",y0=None,dy=20):
    """Coax cross-section. a (blue) and b (magenta) are both drawn from the centre."""
    cx,cy,ra,rb=80,75,22,58
    f.circle(cx,cy,rb,fill,0.1,fill,0.15); f.circle(cx,cy,rb,"k",3); f.circle(cx,cy,ra,"k",1.6,"u",0.5)
    for i,(r,lab) in enumerate(pts): f.dot(cx-r,cy,"y",3); f.text(cx-r,cy-12 if i==0 else cy+12,lab,"y",10,it=False)
    t=math.radians(-35); f.arrow(cx,cy,cx+(rb-1.5)*math.cos(t),cy-(rb-1.5)*math.sin(t),"m",1.6,6)
    f.arrow(cx,cy,cx,cy-ra+1,"b",1.8,5); f.dot(cx,cy,"k",2.5)
    f.text(cx+6,cy-12,"a","b",13,"start"); f.text(cx+26,cy+32,"b","m",13)
    lines=[(f"a = {a}","b"),(f"b = {b}","m")]+[(x,"k") for x in (inner,outer,note) if x]
    y=y0 if y0 is not None else 75-(len(lines)-1)*dy/2
    for txt,c in lines: f.text(150,y,txt,c,11,"start",it=False); y+=dy
PF["conductors-06"]=lambda f:coax(f,"1 mm","4 mm","σ = 10⁻⁴ S/m","G′, R (1 m) = ?")
PF["electrostatics-13"]=lambda f:coax(f,"0.5 mm","2 mm","polyethylene, ε_{r} = 2.25","C′ = ?")
PF["magnetostatics-08"]=lambda f:coax(f,"1 mm","4 mm","inner: 5 A, uniform","outer: 5 A return",((11,"0.5"),(46,"3"),(70,"6 mm")),"u","H = ? at each dot")
PF["trig-11"]=lambda f:coax(f,"1 mm","3.5 mm","dielectric area = ?")

# ---------------- electrostatics ----------------
@pf("electrostatics-01")
def _(f):
    pr=proj((120,100),28); axes3(f,pr,2.6)
    a=pr(1,2,0); b=pr(-1,0,2); f.line(*a,*b,"u",1,"4 3")
    charge(f,*a,"2 nC (1, 2, 0)",True,8); charge(f,*b,"−5 nC (−1, 0, 2)",False,8); f.text(255,110,"F on −5 nC = ?","k",11,"end",it=False)
@pf("electrostatics-02")
def _(f):
    f.line(20,110,240,110,"u",1); f.line(130,140,130,15,"u",1); f.text(236,122,"x","u",12); f.text(138,18,"y","u",12,"start")
    charge(f,70,110,"+4 nC at x = −10 cm",True,9); charge(f,190,110,"−4 nC at x = 10 cm",False,9)
    f.dot(130,50); f.text(138,46,"P (0, 10, 0) cm","k",11,"start",it=False); f.text(138,62,"E, V = ?","k",11,"start",it=False)
    f.line(70,110,130,50,"u",1,"3 3"); f.line(190,110,130,50,"u",1,"3 3")
@pf("electrostatics-03")
def _(f):
    cx,cy=110,110; f.ellipse(cx,cy,70,18,"m",2.4); f.line(cx,cy,cx,15,"u",1); f.text(cx+6,18,"z","u",12,"start")
    f.dot(cx,40); f.text(cx+8,40,"z = 20 cm: E = ?","k",11,"start",it=False); f.line(cx,cy,cx+70,cy,"k",1); f.text(cx+35,cy+10,"10 cm","k",10,it=False)
    f.text(cx-74,cy-20,"ρ_{ℓ} = 5 nC/m","m",11,"start",it=False)
@pf("electrostatics-04")
def _(f):
    cx,cy=110,110; f.ellipse(cx,cy,80,20,"b",1.6); f.path(f"M{cx-80},{cy} A80,20 0 1 0 {cx+80},{cy} A80,20 0 1 0 {cx-80},{cy}","b",0.1,"b",None,0.2)
    f.line(cx,cy,cx,15,"u",1); f.dot(cx,55); f.text(cx+8,55,"10 cm above: E = ?","k",11,"start",it=False)
    f.line(cx,cy,cx+80,cy,"k",1); f.text(cx+40,cy+10,"20 cm","k",10,it=False); f.text(20,135,"ρ_{s} = 1 μC/m²","b",11,"start",it=False)
@pf("electrostatics-05")
def _(f):
    f.line(110,10,110,140,"m",3); f.text(116,14,"ρ_{ℓ}","m",13,"start")
    f.ellipse(110,40,45,10,"g",1.4,"4 3"); f.ellipse(110,110,45,10,"g",1.4,"4 3"); f.line(65,40,65,110,"g",1.4,"4 3"); f.line(155,40,155,110,"g",1.4,"4 3")
    f.line(110,75,155,75,"k",1); f.text(132,66,"ρ","k",12); f.text(160,110,"Gaussian cylinder","g",11,"start",it=False); f.text(170,75,"E = ?","k",12,"start",it=False)
    f.text(170,30,"ρ_{ℓ} = 10 nC/m","m",11,"start",it=False); f.text(170,50,"ρ = 50 cm","k",11,"start",it=False)
@pf("electrostatics-06")
def _(f):
    cx,cy=100,75; f.circle(cx,cy,45,"m",1.6,"m",0.15); f.text(cx,cy-30,"ρ_{v} = 2 μC/m³","m",10,it=False)
    f.line(cx,cy,cx-45*0.7,cy+45*0.7,"k",1); f.text(cx-36,cy+22,"5 cm","k",10,"end",it=False)
    f.dot(cx+18,cy); f.text(cx+18,cy+12,"R = 2 cm","k",10,it=False); f.dot(cx+90,cy); f.text(cx+90,cy+12,"R = 10 cm","k",10,it=False)
    f.text(240,40,"E = ? at each dot","k",11,"end",it=False)
@pf("electrostatics-09")
def _(f):
    charge(f,40,60,"3 nC, fixed",True,10); f.dot(220,60,"b",5); f.circle(90,60,5,"b",1.4,dash="2 2"); f.arrow(212,46,100,46,"b",1.6,6)
    f.text(220,76,"−2 nC","b",11,it=False); f.text(155,32,"W = ?","k",12,it=False)
    f.line(40,92,40,132,"u",1); dim(f,40,90,100,"5 cm"); dim(f,40,220,124,"20 cm")
@pf("electrostatics-10")
def _(f):
    f.poly([(20,75),(240,75),(240,145),(20,145)],"g",0.5,"g",0.15); f.line(20,75,240,75,"k",2)
    f.text(30,20,"medium 1: ε_{r1} = 2","k",11,"start",it=False); f.text(236,134,"medium 2: ε_{r2} = 8","k",11,"end",it=False)
    f.arrow(120,75,160,18,"b",2.2); f.text(166,22,"E_{1} = (2, −3, 5)","b",11,"start",it=False); f.line(120,10,120,140,"u",1,"4 3")
    f.arrow(70,128,140,104,"m",2.2,7); f.text(146,104,"E_{2} = ?","m",11,"start",it=False); f.text(236,86,"z = 0","u",10,"end",it=False)
@pf("electrostatics-11")
def _(f):
    f.poly([(20,90),(240,90),(240,140),(20,140)],"u",1.6,"u",0.3); f.text(130,118,"conductor","k",11,it=False)
    for x in range(50,230,40): f.arrow(x,88,x,40,"b",1.8,6)
    f.text(130,25,"E = 500 V/m (air)","b",11,it=False); f.text(236,104,"ρ_{s} = ?","k",12,"end",it=False)
@pf("electrostatics-14")
def _(f):
    cx,cy=100,75; f.circle(cx,cy,64,"k",2.4); f.circle(cx,cy,32,"k",2.4,"u",0.3)
    f.line(cx,cy,cx+32,cy,"k",1); f.text(cx+16,cy-8,"5 cm","k",10,it=False); f.line(cx,cy,cx-45,cy+45,"k",1); f.text(cx-40,cy+30,"10 cm","k",10,"end",it=False)
    f.text(240,40,"air between","u",11,"end",it=False); f.text(240,62,"C = ?","k",12,"end",it=False)
@pf("calculus-05")
def _(f): pass
del PF["calculus-05"]

# ---------------- phasors ----------------
@pf("phasors-05")
def _(f):
    source(f,40,40,110); f.text(40,128,"10 cos 1000t V","k",11,it=False)
    f.line(40,40,80,40,"k",1.6); f.poly([(80,40)]+[(84+5*i,34 if i%2==0 else 46) for i in range(6)]+[(114,40)],"k",1.6,close=False); f.text(97,24,"3 Ω","k",11,it=False)
    f.line(114,40,140,40,"k",1.6); f.path("M140,40 "+" ".join("a7,7 0 0 1 14,0" for _ in range(4)),"k",1.6); f.text(168,24,"4 mH","k",11,it=False)
    f.line(196,40,210,40,"k",1.6); f.line(210,40,210,110,"k",1.6); f.line(40,110,210,110,"k",1.6); f.arrow(60,52,90,52,"b",1.4,6); f.text(75,64,"i(t) = ?","b",11,it=False)

# ---------------- magnetostatics ----------------
@pf("magnetostatics-01")
def _(f):
    pr=proj((100,100)); o=pr(0,0,0)
    f.arrow(*o,*pr(60,0,0),"b",2.2); f.arrow(*o,*pr(0,0,70),"m",2.2); f.dot(*o,"k",4)
    a=pr(60,0,0); f.text(a[0]+30,a[1]+6,"u = 3×10⁵ x̂ m/s","b",11,"start",it=False); b=pr(0,0,70); f.text(b[0]+8,b[1],"B = 0.5 ẑ T","m",11,"start",it=False)
    f.text(o[0]+12,o[1]+10,"q = 2 μC","k",11,"start",it=False); f.text(220,40,"F = ?","k",12,it=False)
@pf("magnetostatics-02")
def _(f):
    pr=proj((110,120)); f.arrow(*pr(0,0,0),*pr(0,0,100),"b",3); t=pr(0,0,100); f.text(t[0]+8,t[1]+6,"I = 5 A","b",11,"start",it=False)
    f.text(t[0]+8,t[1]+44,"2 m","k",11,"start",it=False)
    for z in (20,55,90): f.arrow(*pr(-30,-60,z-10),*pr(30,-60,z-10),"m",1.4,6)
    a=pr(30,-60,80); f.text(200,70,"B = 0.2 x̂ T","m",11,it=False); f.text(200,40,"F = ?","k",12,it=False)
@pf("magnetostatics-03")
def _(f):
    f.arrow(80,140,80,12,"b",3); f.text(88,18,"I = 10 A","b",11,"start",it=False)
    f.ellipse(80,80,55,14,"g",1.4); f.dot(135,80); f.line(80,80,135,80,"k",1); f.text(108,72,"5 cm","k",10,it=False); f.text(144,80,"H, B = ?","k",11,"start",it=False)
@pf("magnetostatics-04")
def _(f):
    f.line(60,20,60,130,"b",3); f.arrow(60,90,60,60,"b",3); f.text(68,100,"2 A","b",11,"start",it=False); vdim(f,40,20,130,"1 m","u","end")
    f.dot(160,75); f.line(60,75,160,75,"k",1,"4 3"); f.text(110,66,"20 cm","k",10,it=False); f.text(168,75,"H = ?","k",12,"start",it=False)
    f.line(60,20,160,75,"u",1,"2 3"); f.line(60,130,160,75,"u",1,"2 3")
@pf("magnetostatics-05")
def _(f):
    cx,cy=110,110; f.ellipse(cx,cy,60,16,"b",2.4); f.arrow(cx+10,cy+16,cx-10,cy+16,"b",2,7); f.text(cx+66,cy,"3 A","b",11,"start",it=False)
    f.line(cx,cy,cx,15,"u",1); f.dot(cx,cy,"k",3); f.dot(cx,50); f.text(cx+8,50,"10 cm up: H = ?","k",11,"start",it=False)
    f.text(cx,cy+34,"centre: H = ?","k",10,it=False); f.line(cx,cy,cx-60,cy,"k",1); f.text(cx-30,cy-8,"10 cm","k",10,it=False)
@pf("magnetostatics-06")
def _(f):
    f.poly([(70,15),(170,15),(170,115),(70,115)],"b",2.4); f.arrow(110,15,130,15,"b",2,7); dim(f,70,170,128,"20 cm")
    f.dot(120,65); f.text(128,65,"H = ?","k",11,"start",it=False); f.text(176,30,"1 A","b",11,"start",it=False)
def solenoid(f,length,turns,note,radius=None):
    for x in range(50,216,12): f.ellipse(x,70,6,30,"b",1.4)
    dim(f,50,214,118,length); f.text(132,20,turns,"b",11,it=False); f.text(132,142,note,"k",11,it=False)
    if radius: f.line(228,70,228,40,"k",1); f.text(234,55,radius,"k",10,"start",it=False)
PF["magnetostatics-07"]=lambda f:solenoid(f,"25 cm","500 turns, 2 A","H, B = ? (air core, then iron with μ_{r} = 200)")
PF["magnetostatics-11"]=lambda f:solenoid(f,"25 cm","500 turns, r = 1 cm, air core","L, energy = ?")
@pf("magnetostatics-09")
def _(f):
    cx,cy=100,75; f.circle(cx,cy,62,"u",1.4); f.circle(cx,cy,34,"u",1.4)
    for a in range(0,360,20):
        t=math.radians(a); f.line(cx+30*math.cos(t),cy-30*math.sin(t),cx+66*math.cos(t),cy-66*math.sin(t),"b",1.4)
    f.line(cx,cy,cx+48,cy,"k",1); f.text(cx+24,cy-8,"5 cm","k",10,it=False)
    f.text(240,40,"N = 200, I = 1 A","b",11,"end",it=False); f.text(240,62,"H = ? inside","k",11,"end",it=False); f.text(240,84,"and outside","k",11,"end",it=False)
@pf("magnetostatics-10")
def _(f):
    f.arrow(80,140,80,12,"b",3); f.arrow(180,140,180,12,"b",3); f.text(72,20,"10 A","b",11,"end",it=False); f.text(188,20,"20 A","b",11,"start",it=False)
    dim(f,80,180,80,"5 cm"); f.text(130,130,"F per metre = ?","k",11,it=False)
@pf("magnetostatics-12")
def _(f):
    f.poly([(20,75),(240,75),(240,145),(20,145)],"u",0.5,"u",0.3); f.line(20,75,240,75,"k",2)
    f.text(30,20,"air (z > 0)","k",11,"start",it=False); f.text(30,138,"iron, μ_{r} = 1000","k",11,"start",it=False)
    f.arrow(80,130,170,80,"m",2.2); f.text(236,118,"B = (1.2, 0, 0.4) T","m",11,"end",it=False); f.arrow(120,75,140,25,"b",2); f.text(146,28,"B = ?","b",11,"start",it=False)
@pf("magnetostatics-14")
def _(f):
    for x in range(40,230,30): f.arrow(x,128,x,18,"m",1.2,6)
    f.ellipse(130,80,55,18,"b",2.2,rot=-30); f.arrow(130,80,130+60*math.sin(math.radians(30)),80-60*math.cos(math.radians(30)),"k",2); f.line(130,80,130,25,"u",1,"3 3")
    f.text(140,30,"30°","k",11,"start",it=False); f.text(130,8,"B = 0.2 T","m",11,it=False); f.text(130,145,"r = 5 cm, Φ = ?","k",11,it=False)

# ---------------- time-varying fields ----------------
@pf("time-varying-01")
def _(f):
    for x in range(70,200,25): f.arrow(x,128,x,22,"m",1.3,6)
    for k in range(3): f.ellipse(130,90-k*4,60,16,"b",1.6)
    f.text(130,10,"B = 0.1 cos(120πt) ẑ T","m",11,it=False); f.text(20,145,"10 turns, A = 0.05 m²","b",11,"start",it=False); f.text(250,145,"V_{emf} = ?","k",12,"end",it=False)
@pf("time-varying-02")
def _(f):
    f.line(30,35,240,35,"k",2); f.line(30,115,240,115,"k",2); f.line(30,35,30,115,"k",2)
    f.line(160,30,160,120,"b",4); f.arrow(165,75,215,75,"y",2.2); f.text(220,75,"4 m/s","y",11,"start",it=False)
    for x in range(55,150,28):
        for y in (55,95): f.text(x,y,"×","m",14,it=False)
    f.text(30,135,"B = 0.3 T into page","m",11,"start",it=False); vdim(f,150,35,115,"0.5 m","b","end"); f.text(250,135,"V_{emf}, I, F, P = ?","k",11,"end",it=False); f.text(24,75,"R = 2 Ω","k",11,"end",it=False)
@pf("time-varying-03")
def _(f):
    f.line(40,20,40,130,"u",3); f.line(220,20,220,130,"u",3); f.text(32,75,"N","k",14,"end",it=False); f.text(228,75,"S","k",14,"start",it=False)
    for y in (40,75,110): f.arrow(50,y,210,y,"m",1.2,6)
    f.ellipse(130,75,22,50,"b",2.4); f.arc(130,75,64,70,110,"k",1.4,True); f.text(130,8,"60 rev/s","k",11,it=False)
    f.text(130,142,"100 turns, 100 cm², B = 0.5 T: peak and rms EMF = ?","k",10,it=False)
@pf("time-varying-04")
def _(f):
    f.ellipse(130,95,70,22,"b",2.2)
    for x in range(90,180,20): f.arrow(x,135,x,28,"m",1.4,6)
    f.text(130,12,"B up, getting stronger","m",11,it=False); f.text(130,146,"current direction = ?","k",11,it=False)
@pf("time-varying-05")
def _(f):
    f.poly([(90,30),(170,30),(170,120),(90,120)],"u",8);
    for y in range(40,112,9): f.ellipse(90,y,10,4,"b",1.3);
    for y in range(36,116,5): f.ellipse(170,y,10,2,"m",1.1)
    f.text(60,20,"N_{1} = 100","b",11,it=False); f.text(200,20,"N_{2} = 500","m",11,it=False)
    f.text(50,75,"10 V rms","b",11,"end",it=False); f.text(186,75,"250 Ω","m",11,"start",it=False); f.text(130,142,"V_{2}, I_{1}, I_{2} = ?","k",11,it=False)

# ---------------- boundaries ----------------
def normal(f,left,right,inc,ask,metal=False):
    f.poly([(130,10),(250,10),(250,140),(130,140)],"u" if metal else "g",0.5,"u" if metal else "g",0.35 if metal else 0.15); f.line(130,10,130,140,"k",3 if metal else 1.8)
    f.arrow(30,60,120,60,"b",2.2); f.text(75,48,inc,"b",11,it=False); f.arrow(120,92,40,92,"m",1.6,6); f.text(80,106,"reflected = ?","m",10,it=False)
    if not metal: f.arrow(140,75,230,75,"y",1.6,6); f.text(190,62,"transmitted = ?","y",10,it=False)
    f.text(70,132,left,"k",11,it=False); f.text(190,132,right,"k",11,it=False)
    if ask: f.text(130,8+0,"","k",1)
PF["boundaries-01"]=lambda f:normal(f,"air","glass, ε_{r} = 4","incident",None)
PF["boundaries-02"]=lambda f:normal(f,"air","ε_{r} = 9","10 V/m",None)
PF["boundaries-03"]=lambda f:normal(f,"air","perfect conductor","1 GHz, 5 V/m",None,True)
PF["boundaries-04"]=lambda f:normal(f,"air","sea: σ = 4 S/m, ε_{r} = 81","1 MHz",None)
@pf("boundaries-05")
def _(f):
    f.poly([(110,10),(150,10),(150,140),(110,140)],"m",0.8,"m",0.2); f.poly([(150,10),(250,10),(250,140),(150,140)],"g",0.5,"g",0.15)
    f.arrow(20,75,105,75,"b",2.2); f.text(60,62,"light","b",11,it=False); f.text(60,128,"air","k",11,it=False); f.text(200,128,"glass, n = 1.5","k",11,it=False)
    f.text(130,24,"n = ?","m",11,it=False); f.text(130,128,"d = ?","m",11,it=False)
def snell(f,n1,n2,thi,ask_t=True,label_i=None,tir=False,brewster=False):
    top,bot=("g",None) if tir else (None,"g")
    if tir: f.poly([(20,8),(240,8),(240,75),(20,75)],"g",0.5,"g",0.15)
    else: f.poly([(20,75),(240,75),(240,145),(20,145)],"g",0.5,"g",0.15)
    f.line(20,75,240,75,"k",1.8); f.line(130,8,130,142,"u",1,"4 3"); f.text(232,62,n1,"k",11,"end",it=False); f.text(232,92,n2,"k",11,"end",it=False)
    t=math.radians(thi); L=70; x0,y0=130-L*math.sin(t),75-L*math.cos(t)
    f.arrow(x0,y0,129,74,"b",2.2); f.arc(130,75,26,90,90+thi,"b",1.2); f.text(118,36,label_i or f"{thi}°","b",11,"end",it=False)
    if not tir: f.arrow(130,75,170,140,"y",1.6,6); f.text(176,128,"θ_{t} = ?","y",11,"start",it=False)
    f.arrow(131,74,130+L*math.sin(t),75-L*math.cos(t),"m",1.6,6)
PF["boundaries-06"]=lambda f:snell(f,"air","water, n = 1.33",30)
PF["boundaries-10"]=lambda f:snell(f,"air","ε_{r} = 4",30)
PF["boundaries-09"]=lambda f:snell(f,"air","glass, n = 1.5",56,label_i="θ_{B} = ?")
PF["boundaries-11"]=lambda f:snell(f,"air","lake, n = 1.33",53,label_i="θ_{B} = ?")
PF["boundaries-07"]=lambda f:snell(f,"glass, n = 1.5","air",45,label_i="θ_{c} = ?",tir=True)
@pf("boundaries-08")
def _(f):
    f.poly([(40,35),(250,35),(250,115),(40,115)],"u",1,"u",0.1); f.poly([(40,55),(250,55),(250,95),(40,95)],"g",1,"g",0.2)
    f.line(40,20,40,130,"k",1.4); f.arrow(5,40,40,75,"b",2); f.line(40,75,85,55,"b",2); f.line(85,55,130,95,"b",2)
    f.text(10,30,"θ_{a} = ?","b",11,"start",it=False); f.text(160,25,"cladding n_{c} = 1.49","u",11,it=False); f.text(170,75,"core n_{f} = 1.52","g",11,it=False)

# ---------------- transmission lines ----------------
PF["tline-01"]=None  # filled below with the ladder from the glossary
PF["tline-05"]=lambda f:tline(f,"Z₀ = 50 Ω","72 + j42 Ω","1.5λ",zin=True)
PF["tline-06"]=lambda f:tline(f,"Z₀ = 50 Ω","25 + j25 Ω","ℓ = 0 … 0.45λ",zin=True)
PF["tline-07"]=lambda f:tline(f,"Z₀ = 75 Ω, VF 0.55",None,"13 cm, 900 MHz",zin=True,end="open")
PF["tline-11"]=lambda f:tline(f,"Z₀ = 50 Ω","40 + j70 Ω","0.18λ",zin=True)
PF["tline-12"]=lambda f:tline(f,"Z₀ = 50 Ω, u_{p} = 0.7c",None,"ℓ = ? for +j100 Ω at 2.4 GHz",end="short")
PF["tline-13"]=lambda f:tline(f,"Z₀ = 50 Ω",None,"ℓ = ? for 2 pF at 1 GHz",end="open")
PF["tline-14"]=lambda f:tline(f,"Z₀ = 50 Ω","25 − j40 Ω","0.35λ",gen=("12 V","50 Ω"),zin=True)
PF["tline-15"]=lambda f:tline(f,"Z₀ = 50 Ω","150 Ω","0.2λ",gen=("20 V","75 Ω"),zin=True)
PF["reflection-01"]=lambda f:tline(f,"Z₀ = 60 Ω","20 Ω",note="incident V₀⁺ = 7 mV∠180°   V₀⁻ = ?")
PF["reflection-02"]=lambda f:tline(f,"Z₀ = 72 Ω","60 Ω",note="Γ_{L}, VSWR = ?")
PF["reflection-04"]=lambda f:tline(f,"Z₀ = 75 Ω","30 + j45 Ω",note="d_{max}, d_{min} = ?")
PF["reflection-05"]=lambda f:tline(f,"Z₀ = 50 Ω","100 − j100 Ω",note="V₀⁺ = 4 V∠30°:  V₀⁻, V_{L} = ?")
@pf("reflection-03")
def _(f):
    tline(f,"Z₀ = 50 Ω","20 − j35 Ω"); f.line(80,48,80,102,"b",1.4,"4 3"); f.text(80,40,"z = −0.3λ: Z = ?","b",11,it=False); f.text(200,118,"z = 0","u",10,it=False)
@pf("reflection-07")
def _(f):
    tline(f,"Z₀ = 50 Ω","Z_{L} = ?"); f.text(112,20,"VSWR = 3","k",11,it=False); dim(f,128,200,118,"first min 0.12λ from load")
@pf("matching-01","matching-02","matching-09")
def _(f): pass
def series_match(f,ZL,Z0,src,freq):
    x0=source(f,22,55,95,None,src); line2(f,x0,60); f.poly([(60,48),(84,48),(84,62),(60,62)],"m",1.6); f.text(72,26,"jX = ?","m",11,it=False)
    f.line(84,55,100,55,"k",2); line2(f,100,200); f.line(60,95,100,95,"k",2); f.text(150,75,Z0,"k",11,it=False); load_box(f,200,55,95,ZL); dim(f,100,200,118,"ℓ = ?")
    f.text(130,142,freq,"u",11,it=False)
PF["matching-01"]=lambda f:series_match(f,"35 − j50 Ω","Z₀ = 100 Ω","100 Ω","1 GHz")
PF["matching-02"]=lambda f:series_match(f,"35 − j50 Ω","Z₀ = 100 Ω","100 Ω","1 GHz (series or shunt element)")
PF["matching-09"]=lambda f:series_match(f,"100 + j80 Ω","Z₀ = 50 Ω","50 Ω","2 GHz")
def stub_match(f,ZL,Z0,kind):
    line2(f,20,200); load_box(f,200,55,95,ZL); f.text(60,75,Z0,"k",11,it=False)
    f.line(110,55,110,12,"m",2); f.line(124,55,124,12,"m",2)
    if kind=="short": f.line(110,12,124,12,"m",3)
    f.text(130,22,f"{kind} stub, ℓ = ?","m",11,"start",it=False); dim(f,117,200,118,"d = ?")
PF["matching-04"]=lambda f:stub_match(f,"200 + j160 Ω","Z₀ = 100 Ω","open")
PF["matching-05"]=lambda f:stub_match(f,"200 + j160 Ω","Z₀ = 100 Ω","short")
PF["matching-08"]=lambda f:stub_match(f,"30 − j40 Ω","Z₀ = 50 Ω","short")
def qwt(f,Z0,ZL,note,d=None):
    f.line(10,55,90,55,"k",2); f.line(10,95,90,95,"k",2); f.line(90,48,170,48,"m",2.6); f.line(90,102,170,102,"m",2.6); f.line(90,48,90,55,"k",2); f.line(90,95,90,102,"k",2)
    f.line(170,48,170,55,"k",2); f.line(170,95,170,102,"k",2)
    if d: line2(f,170,205); load_box(f,205,55,95,ZL); dim(f,170,205,118,d)
    else: load_box(f,170,55,95,ZL)
    f.text(50,75,Z0,"k",11,it=False); f.text(130,75,"Z₁ = ?","m",11,it=False); f.text(130,36,"λ/4","m",11,it=False); f.text(130,146,note,"u",11,it=False)
PF["matching-03"]=lambda f:qwt(f,"50 Ω","170 Ω","(b) also with a shorted shunt stub")
PF["matching-06"]=lambda f:qwt(f,"75 Ω","300 Ω","600 MHz, ε_{r} = 2.2: length = ?")
PF["matching-07"]=lambda f:qwt(f,"50 Ω","60 + j40 Ω","at a V max or V min","d = ?")
def step_line(f,vs,rs,Z0,load,note):
    x0=source(f,22,55,95,vs,rs,step=True); line2(f,x0,200); f.text(130,75,Z0,"k",11,it=False)
    if load=="open": f.text(206,75,"open","k",11,"start",it=False)
    else: load_box(f,200,55,95,load)
    f.text(130,128,note,"u",11,it=False)
PF["transients-01"]=lambda f:step_line(f,"10 V","30 Ω","Z₀ = 50 Ω","150 Ω","8 cm, u_{p} = 0.67c")
PF["transients-02"]=lambda f:step_line(f,"12 V","25 Ω","Z₀ = 75 Ω","225 Ω","300 m, u_{p} = 2×10⁸ m/s")
PF["transients-03"]=lambda f:step_line(f,"9 V","150 Ω","Z₀ = 50 Ω","open","one-way delay T")

# ---------------- trig and geometry ----------------
@pf("trig-03")
def _(f):
    A=(30,120);B=(190,120);C=(190,28); f.poly([A,B,C],"k",1.8); f.poly([(180,120),(180,110),(190,110)],"k",1.2,close=False)
    f.arc(*A,30,0,30,"y"); f.text(A[0]+44,A[1]-8,"30°","y",11,it=False); f.text(100,60,"5 m","k",12,"end",it=False)
    f.text(196,74,"height = ?","m",11,"start",it=False); f.text(110,134,"run = ?","b",11,it=False)
def tri(f,labels,ang=None):
    A=(30,125);B=(230,125);C=(95,30); f.poly([A,B,C],"k",1.8)
    f.text(A[0]-8,A[1]+6,"A","k",13); f.text(B[0]+8,B[1]+6,"B","k",13); f.text(C[0],C[1]-12,"C","k",13)
    pos={"a":(172,72),"b":(50,72),"c":(130,138),"A":(66,114),"B":(200,114),"C":(98,52)}
    for k,v in labels.items():
        x,y=pos[k]; f.text(x,y,v,"m" if "?" in v else "b",11,it=False)
PF["trig-04"]=lambda f:tri(f,{"a":"a = 5","b":"b = 7","C":"60°","c":"c = ?","A":"?","B":"?"})
PF["trig-05"]=lambda f:tri(f,{"A":"40°","B":"75°","a":"a = 10","b":"b = ?","c":"c = ?","C":"?"})
PF["trig-16"]=lambda f:tri(f,{"b":"6","c":"8","A":"40°","a":"area = ?"})
@pf("trig-10")
def _(f):
    cx,cy,r=50,120,100; f.line(cx,cy,cx+r,cy); f.line(cx,cy,*P(cx,cy,r,68.75)); f.arc(cx,cy,r,0,68.75,"b",3)
    f.path(f"M{cx},{cy} L{cx+r},{cy} A{r},{r} 0 0 0 {P(cx,cy,r,68.75)[0]:.1f},{P(cx,cy,r,68.75)[1]:.1f} Z","g",0.1,"g",None,0.15)
    f.arc(cx,cy,24,0,68.75,"y"); f.text(cx+36,cy-16,"1.2 rad","y",10,"start",it=False); f.text(cx+50,cy+12,"10 cm","k",11,it=False)
    f.text(200,40,"arc s = ?","b",11,it=False); f.text(200,62,"area = ?","g",11,it=False)
@pf("trig-13")
def _(f):
    f.dot(40,75,"y",5); f.text(40,92,"source","u",10,it=False)
    for a in range(0,360,45): f.line(40,75,40+18*math.cos(math.radians(a)),75-18*math.sin(math.radians(a)),"y",1)
    f.line(220,50,220,100,"b",4); f.line(40,75,220,50,"u",1,"3 3"); f.line(40,75,220,100,"u",1,"3 3"); dim(f,40,220,125,"10 m")
    f.text(228,75,"1 m²","b",11,"start",it=False); f.text(130,30,"Ω = ?, fraction = ?","k",11,it=False)
def point3(f,lab,R,th,ph,ask="(x, y, z) = ?"):
    pr=lambda x,y,z:(95+1.2*(y-0.28*x),105-1.2*(z-0.2*x)); axes3(f,pr,62)
    t,p=math.radians(th),math.radians(ph); x,y,z=R*math.sin(t)*math.cos(p),R*math.sin(t)*math.sin(p),R*math.cos(t)
    o=pr(0,0,0); q=pr(x,y,z); b=pr(x,y,0); f.line(*o,*q,"b",2); f.line(*o,*b,"u",1,"3 3"); f.line(*b,*q,"u",1,"3 3"); f.dot(*q,"y")
    a1=[pr(18*math.sin(t*i/20)*math.cos(p),18*math.sin(t*i/20)*math.sin(p),18*math.cos(t*i/20)) for i in range(21)]; f.poly(a1,"g",1.4,close=False)
    a2=[pr(14*math.cos(p*i/20),14*math.sin(p*i/20),0) for i in range(21)]; f.poly(a2,"m",1.4,close=False)
    f.text(255,20,lab,"k",11,"end",it=False); f.text(255,140,ask,"k",11,"end",it=False)
PF["trig-14"]=lambda f:point3(f,"R = 2, θ = 60°, φ = 30°",90,60,30)
PF["vectors-04"]=lambda f:point3(f,"R = 4, θ = 60°, φ = 150°",80,60,150,"(x, y, z), ρ = ?")
@pf("vectors-03")
def _(f):
    pr=proj((95,110),11); axes3(f,pr,6.5)
    q=pr(3,4,5); b=pr(3,4,0); o=pr(0,0,0); f.line(*o,*q,"b",2); f.line(*o,*b,"u",1,"3 3"); f.line(*b,*q,"u",1,"3 3"); f.dot(*q,"y")
    f.text(q[0]+8,q[1],"P (3, 4, 5)","k",11,"start",it=False); f.text(250,140,"(ρ, φ, z), (R, θ, φ) = ?","k",11,"end",it=False)
def two_points(f,p1,p2,l1,l2):
    pr=proj((70,110),13); axes3(f,pr,6.5)
    a=pr(*p1); b=pr(*p2); f.arrow(*a,*b,"b",2.2); f.dot(*a); f.dot(*b); f.text(a[0]-6,a[1]-10,l1,"k",11,"end",it=False); f.text(b[0],b[1]+16,l2,"k",11,it=False)
    f.text(250,140,"R₁₂, |R₁₂|, unit vector = ?","k",10,"end",it=False)
PF["trig-15"]=lambda f:two_points(f,(1,2,3),(4,6,3),"P₁ (1, 2, 3)","P₂ (4, 6, 3)")
PF["vectors-02"]=lambda f:two_points(f,(1,2,3),(4,-2,3),"P₁ (1, 2, 3)","P₂ (4, −2, 3)")
@pf("vectors-11")
def _(f):
    cx=110; f.ellipse(cx,30,60,14,"b",1.6); f.ellipse(cx,120,60,14,"b",1.6,"4 3"); f.line(cx-60,30,cx-60,120,"b",1.6); f.line(cx+60,30,cx+60,120,"b",1.6)
    f.line(cx,30,cx+60,30,"k",1); f.text(cx+30,22,"ρ = 2","k",11,it=False); vdim(f,cx+74,30,120,"z = 0 … 3","u")
    for a in (0,60,120,180,240,300): f.arrow(cx,75,cx+40*math.cos(math.radians(a)),75-12*math.sin(math.radians(a)),"y",1.4,5)
    f.text(20,140,"A = ρ̂ ρ","y",11,"start",it=False)
@pf("vectors-12")
def _(f):
    cx,cy=110,80; f.ellipse(cx,cy,80,24,"b",1.6); f.path(f"M{cx-80},{cy} A80,24 0 1 0 {cx+80},{cy} A80,24 0 1 0 {cx-80},{cy}","b",0.1,"b",None,0.12)
    f.arrow(cx+10,cy+24,cx-10,cy+24,"b",2,7); f.arrow(cx,cy,cx,cy-60,"g",2); f.text(cx+6,cy-58,"ds along +ẑ","g",11,"start",it=False)
    f.line(cx,cy,cx+80,cy,"k",1); f.text(cx+40,cy+10,"ρ = 3","k",11,it=False); f.text(20,140,"A = φ̂ ρ","y",11,"start",it=False)
@pf("vectors-13")
def _(f):
    f.line(40,130,230,130,"u",1); f.line(40,130,40,10,"u",1); f.text(226,140,"x","u",11); f.text(30,14,"y","u",11)
    X=lambda x:40+x*150; Y=lambda y:130-y*55
    f.poly([(X(0),Y(0)),(X(1),Y(2))],"b",2,close=False); f.poly([(X(i/40),Y(2*(i/40)**2)) for i in range(41)],"m",2,close=False)
    f.dot(X(0),Y(0)); f.dot(X(1),Y(2)); f.text(X(1)+6,Y(2),"(1, 2)","k",11,"start",it=False)
    f.text(236,64,"F = x̂ y + ŷ x","k",11,"end",it=False); f.text(X(0.45),Y(1.15),"(a) y = 2x","b",11,"end",it=False); f.text(X(0.75),Y(0.6),"(b) y = 2x²","m",11,"start",it=False)
@pf("vectors-14")
def _(f):
    cx,cy,r=110,85,60; f.circle(cx,cy,r,"u",1.2); f.ellipse(cx,cy,r,14,"u",1,"3 3")
    y=cy-r*math.cos(math.radians(60)); x=r*math.sin(math.radians(60)); f.ellipse(cx,y,x,8,"b",1.6)
    f.path(f"M{cx-x:.1f},{y:.1f} A{r},{r} 0 0 1 {cx+x:.1f},{y:.1f}","b",0.1,"b",None,0.3)
    f.line(cx,cy,cx,cy-r-10,"u",1); f.line(cx,cy,cx+x,y,"k",1); f.arc(cx,cy,18,60,90,"y"); f.text(cx+10,cy-28,"60°","y",10,"start",it=False)
    f.text(cx+30,cy+8,"R = 2 m","k",11,it=False); f.text(240,40,"cap area = ?","b",11,"end",it=False)
@pf("vectors-15")
def _(f):
    pr=proj((85,108),1.0)
    def P3(r,p,z): return pr(r*55*math.cos(p),r*55*math.sin(p),z*25)
    f.line(*P3(0,0,0),*P3(0,0,3.8),"u",1,"4 3"); zt=P3(0,0,3.8); f.text(zt[0],zt[1]-8,"z","u",12); f.line(*P3(0,0,0),*P3(1,0,0),"u",1,"4 3"); f.line(*P3(0,0,0),*P3(1,math.pi/2,0),"u",1,"4 3")
    for z in (0,3):
        for r in (1,2): f.poly([P3(r,math.pi/2*i/20,z) for i in range(21)],"k",1.4,close=False)
        for p in (0,math.pi/2): f.line(*P3(1,p,z),*P3(2,p,z),"k",1.4)
    for r in (1,2):
        for p in (0,math.pi/2): f.line(*P3(r,p,0),*P3(r,p,3),"k",1.4)
    f.text(214,25,"1 ≤ ρ ≤ 2 m","k",11,"start",it=False); f.text(214,45,"0 ≤ φ ≤ 90°","k",11,"start",it=False); f.text(214,65,"0 ≤ z ≤ 3 m","k",11,"start",it=False); f.text(214,95,"V = ?","k",12,"start",it=False)
@pf("vectors-16")
def _(f):
    cx,cy,r=100,85,62; f.circle(cx,cy,r,"u",1.2); f.line(cx,cy,cx,cy-r-10,"u",1)
    y=cy-r*math.cos(math.radians(60)); x=r*math.sin(math.radians(60)); f.ellipse(cx,y,x,10,"u",1,"3 3")
    pts=[(cx+x*math.cos(math.radians(-90+a)),y-10*math.sin(math.radians(-90+a))) for a in range(0,46,3)]; f.poly(pts,"b",3,close=False)
    f.line(cx,cy,cx,y,"u",1,"3 3"); f.line(cx,y,*pts[0],"k",1); f.text(cx+14,y-6,"R sin θ","k",10,"start",it=False)
    f.text(240,40,"R = 2 m, θ = 60°","k",11,"end",it=False); f.text(240,62,"φ: 0 → 45°","k",11,"end",it=False); f.text(240,84,"arc = ?","b",11,"end",it=False)

def build(pid):
    from glossary_figs import F as GF
    fn=PF.get(pid)
    if fn is None and pid=="tline-01": fn=GF["ladder"][0]
    if fn is None: return None
    f=Fig(); fn(f)
    return f.svg("Setup for this problem").replace(f'viewBox="0 0 {f.w} {f.h}"',f'viewBox="-24 -6 {f.w+64} {f.h+12}"',1)
IDS=[k for k,v in PF.items() if v is not None or k=="tline-01"]
