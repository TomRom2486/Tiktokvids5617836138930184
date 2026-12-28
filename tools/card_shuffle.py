from engine import *
RD=(.88,.12,.18);BK=(.1,.1,.14)
def suit(c,k,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(*(RD if k in"hd" else BK))
    if k=="d":c.move_to(0,-1);c.line_to(.7,0);c.line_to(0,1);c.line_to(-.7,0);c.close_path();c.fill()
    elif k=="c":
        for a,b in((0,-.45),(-.45,.2),(.45,.2)):c.arc(a,b,.43,0,7);c.fill()
        poly(c,[(-.1,0),(.1,0),(.3,1),(-.3,1)],BK)
    else:
        if k=="s":c.save();c.rotate(math.pi);c.translate(0,.05)
        c.move_to(0,.95);c.curve_to(-1.5,-.1,-.8,-1.2,0,-.45);c.curve_to(.8,-1.2,1.5,-.1,0,.95);c.fill()
        if k=="s":c.restore();poly(c,[(-.08,0),(.08,0),(.3,1),(-.3,1)],BK)
    c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def card(c,x,y,w,v=None,k="h",rot=0):
    h=w*1.42;c.save();c.translate(x,y);c.rotate(rot);c.set_source_rgba(0,0,0,.25);rr(c,-w/2+7,-h/2+9,w,h,w*.09);c.fill()
    rr(c,-w/2,-h/2,w,h,w*.09);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(.55,.58,.65);c.set_line_width(2);c.stroke()
    if v is None:
        rr(c,-w*.42,-h*.44,w*.84,h*.88,w*.06);c.set_source_rgb(.15,.3,.75);c.fill_preserve();c.clip();c.set_source_rgba(1,1,1,.35);c.set_line_width(w*.025)
        for i in range(-12,13):c.move_to(i*w*.14-h,-h);c.line_to(i*w*.14+h,h);c.move_to(i*w*.14+h,-h);c.line_to(i*w*.14-h,h)
        c.stroke()
    else:
        suit(c,k,0,w*.08,w*.25);c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(w*.24);c.set_source_rgb(*(RD if k in"hd" else BK));c.move_to(-w*.42,-h*.3);c.show_text(v)
    c.restore()
felt=lambda c:bg(c,(.1,.55,.35),(.02,.25,.18))
def k0(c,t):
    felt(c);r=random.Random(3)
    for i in range(16):
        a=(i-7.5)*.11*ease(t/.9);z=math.sin(t*5+i*.5)*14
        card(c,W/2+math.sin(a)*560,1700-math.cos(a)*420+z,240,*( ("A","h") if i==15 else ()),rot=a)
def k1(c,t):
    bg(c,(.2,.55,.95),(.1,.2,.6));P=[(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)];D=[("A","s"),("K","h"),("Q","c")]
    for i,p in enumerate(P):
        q=back((t-.5-i*.35)/.3)
        if q<=0:continue
        x0,y0=300+(i%2)*480,1040+(i//2)*235
        for j,d in enumerate(p):card(c,x0+(j-1)*125,y0,115*q,*D[d])
def k2(c,t):
    bg(c,(.55,.25,.8),(.25,.08,.45));V="A 2 3 4 5 6 7 8 9 10".split()
    for i in range(10):
        s=int(t*5);o=list(range(10));random.Random(s).shuffle(o);card(c,180+(i%5)*180,1130+(i//5)*270,155,V[o[i]],"hscd"[o[i]%4])
def k3(c,t):
    bg(c,(.95,.3,.35),(.35,.05,.2));n=str(math.factorial(52));m=int(68*clamp((t-.8)/2))
    for i in range(m):text(c,n[i],1010+(i//10)*92,74,YEL if i==0 else WHT,1,135+(i%10)*90)
def k4(c,t):space(c,t);earth(c,W/2,1290,300+8*math.sin(t*3))
def space(c,t):bg(c,(.03,.04,.14),(.1,.05,.27));stars(c,t)
def k5(c,t):
    space(c,t);r=random.Random(5);e=ease(t/2.5);cy=1290
    for _ in range(260):
        a=r.random()*6.283;d=r.uniform(20,520)*e;c.set_source_rgba(1,r.uniform(.5,1),r.uniform(.3,1),.9);c.arc(W/2+d*math.cos(a),cy+d*math.sin(a)*.7,r.uniform(3,11),0,7);c.fill()
    ball(c,W/2,cy,60*(1.6-e),(1,1,.9),(1,.7,.3),(1,.7,.3))
    for i in range(6):
        a=i*1.047+t*.6;card(c,W/2+330*math.cos(a)*e,cy+230*math.sin(a)*e,90*e+1,rot=a+t)
def k6(c,t):
    bg(c,(.16,.18,.28),(.05,.06,.12));rr(c,120,1200,840,130,65);c.set_source_rgb(.3,.33,.45);c.fill();rr(c,132,1212,816,106,53);c.set_source_rgb(.1,.11,.17);c.fill()
    c.set_source_rgb(*GRN);c.arc(160,1265,9+3*math.sin(t*8),0,7);c.fill();text(c,"0%",1450,190,WHT)
def k7(c,t):
    bg(c,(.98,.65,.15),(.75,.2,.1));c.save();c.translate(W/2,1290);c.rotate(t*.25);c.set_source_rgba(1,1,.7,.25)
    for i in range(12):c.rotate(math.pi/6);c.move_to(0,0);c.line_to(-90,-900);c.line_to(90,-900);c.fill()
    c.restore();D=[("7","d"),("K","s"),("3","h"),("A","c"),("9","h")]
    for i,d in enumerate(D):a=(i-2)*.24;card(c,W/2+math.sin(a)*620,1870-math.cos(a)*600,250,*d,rot=a)
def k8(c,t):
    felt(c)
    for i in range(12):card(c,W/2-20+i*2,1330-i*7,330)
    a=ease((t-.4)/.8);card(c,W/2+10+a*190,1246-a*40,330,"A","s",rot=a*.3)
f=math.factorial(52);tries=8e9*13.8e9*365.25*86400
assert len(str(f))==68 and str(f)[0]=="8" and f>1.4e50 and tries/f<1e-39 and math.factorial(10)==3628800
main([(3.6,k0,[("WHAT IF YOU",360,100,WHT,0),("SHUFFLED CARDS",490,110,WHT,.3),("FOREVER?",650,170,YEL,.8)]),
(4.6,k1,[("3 cards",380,120,YEL,0),("= 6 possible orders",540,88,WHT,.6),("Easy.",700,96,GRN,2.9)]),
(4,k2,[("10 cards",380,120,YEL,0),("3,628,800 orders",540,96,WHT,.8),("Uh oh...",710,96,RED,2)]),
(5,k3,[("52 cards",360,130,YEL,0),("The number of orders has",520,80,WHT,.8),("68 DIGITS!",660,150,RED,1.5)]),
(4.4,k4,[("That's more than all the",400,80,WHT,0),("ATOMS ON EARTH!",550,110,YEL,.8),("Way more.",710,90,GRN,2)]),
(5.6,k5,[("Imagine 8 billion people",360,78,WHT,0),("shuffling every second",480,82,WHT,1),("since the BIG BANG",630,100,YEL,2.2)]),
(4,k6,[("How many orders",380,100,WHT,0),("would they have tried?",510,84,WHT,.3),("BASICALLY NONE.",700,110,RED,1.4)]),
(5.6,k7,[("Shuffle a deck well and",340,80,WHT,0),("almost certainly",460,90,YEL,.9),("NOBODY EVER",620,130,RED,1.8),("has had that order before",770,76,WHT,2.4)]),
(4.6,k8,[("Go shuffle a deck.",380,100,WHT,0),("You'll make HISTORY!",530,96,YEL,.8),("Comment your top card!",750,84,GRN,1.9)])],
"If you shuffled cards forever.mp4",(43.7,52,49,38.9))
