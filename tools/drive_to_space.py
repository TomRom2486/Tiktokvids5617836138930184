from engine import *
def car(c,x,y,s=1,rot=0,t=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    poly(c,[(-150,0),(-150,-50),(-95,-60),(-55,-115),(55,-115),(100,-60),(150,-45),(150,0)],(.92,.18,.2))
    poly(c,[(-78,-62),(-46,-102),(-5,-102),(-5,-62)],(.7,.9,1));poly(c,[(8,-62),(8,-102),(48,-102),(80,-62)],(.7,.9,1))
    c.set_source_rgb(1,.95,.5);c.arc(142,-32,11,0,7);c.fill()
    for q in(-85,88):
        c.set_source_rgb(.1,.1,.12);c.arc(q,0,34,0,7);c.fill();c.set_source_rgb(.75,.75,.8);c.arc(q,0,16,0,7);c.fill()
        c.set_source_rgb(.3,.3,.35);c.set_line_width(5);c.move_to(q,0);c.line_to(q+15*math.cos(t*14),15*math.sin(t*14));c.stroke()
    c.restore()
def road(c,x,y0,y1,w,t):
    c.set_source_rgb(.22,.23,.28);c.rectangle(x-w/2,y1,w,y0-y1);c.fill()
    c.save();c.rectangle(x-w/2,y1,w,y0-y1);c.clip();c.set_source_rgb(1,.86,.1);y=y1-120+(t*400)%120
    while y<y0:c.rectangle(x-w*.04,y,w*.08,60);y+=120
    c.fill();c.restore()
def space(c,t,a=(.03,.04,.14),b=(.1,.05,.27)):bg(c,a,b);stars(c,t)
def d0(c,t):
    bg(c,(.03,.04,.16),(.98,.5,.3));stars(c,t,90)
    c.set_source_rgb(.22,.23,.28);c.move_to(-20,1560);c.curve_to(520,1560,800,1500,850,960);c.line_to(1000,960);c.curve_to(960,1640,600,1720,-20,1720);c.close_path();c.fill()
    c.set_source_rgb(1,.86,.1);c.set_line_width(10);c.set_dash([50,40],-t*300);c.move_to(-20,1640);c.curve_to(560,1640,880,1570,925,960);c.stroke();c.set_dash([])
    e=ease(t/3);car(c,200+e*330,1600-e*45,1.15,-.12*e-.03,t)
def d1(c,t):
    bg(c,(.02,.03,.12),(.45,.75,1));stars(c,t,60);road(c,W/2,H,930,230,t)
    for x,y in((180,1500),(880,1350),(200,1180)):
        c.set_source_rgba(1,1,1,.8)
        for a,b,r in((-50,10,40),(0,-10,55),(55,10,42)):c.arc(x+a,y+b+(t*60),r,0,7);c.fill()
    car(c,W/2+45,1560-ease(t/4)*380,1,-math.pi/2,t)
def d2(c,t):
    space(c,t);earth(c,W/2,1800,260);road(c,W/2,1560,1130,90,t);ball(c,W/2,1050,120,(.95,.95,.92),(.5,.5,.55))
    for a,b,r in((-40,-25,24),(35,35,30),(45,-45,16)):c.set_source_rgba(.4,.4,.45,.5);c.arc(W/2+a,1050+b,r,0,7);c.fill()
    car(c,W/2+18,1510-ease((t-.3)/2.2)*260,.42,-math.pi/2,t)
def d3(c,t):
    space(c,t,(.05,.02,.1),(.3,.08,.05));ball(c,W/2,1130,170+5*math.sin(t*6),(1,.95,.5),(1,.55,.05),(1,.6,.1))
    road(c,W/2,1640,1300,60,t);earth(c,W/2,1690,60);car(c,W/2+12,1610-ease((t-.3)/2.5)*230,.3,-math.pi/2,t)
def d4(c,t):
    bg(c,(.98,.6,.2),(.7,.2,.15));e=ease((t-.3)/2);x0,y0,w,h=290,980,500,560
    c.set_source_rgb(.2,.22,.28);c.rectangle(x0-18,y0-18,w+36,h+36);c.fill();c.set_source_rgb(.35,.38,.45);c.rectangle(x0,y0,w,h);c.fill()
    c.save();c.rectangle(x0,y0,w,h);c.clip();y=y0+h-h*.92*e;c.move_to(x0,y0+h);c.line_to(x0,y)
    for i in range(0,w+20,20):c.line_to(x0+i,y+10*math.sin(i/45+t*5))
    c.line_to(x0+w,y0+h);c.close_path();c.set_source_rgb(1,.78,.15);c.fill();c.restore()
    car(c,900,1640,.55,0,0);c.set_source_rgb(.15,.15,.2);c.rectangle(0,1658,W,H);c.fill()
def d5(c,t):
    space(c,t,(.01,.02,.1),(.03,.12,.3));ball(c,W/2,1120,170,(.5,.75,1),(.1,.2,.75),(.2,.4,1))
    c.save();c.arc(W/2,1120,170,0,7);c.clip();c.set_source_rgba(1,1,1,.2);c.rectangle(300,1070,480,16);c.rectangle(300,1170,480,24);c.fill();c.restore()
    c.set_source_rgb(.85,.68,.35);c.rectangle(0,1640,W,H);c.fill()
    for x,s in((250,190),(560,250),(860,160)):poly(c,[(x-s,1645),(x,1645-s*.95),(x+s,1645)],(.95,.78,.42));poly(c,[(x,1645-s*.95),(x+s,1645),(x+s*.25,1645)],(.72,.54,.26))
def d6(c,t):
    space(c,t,(.02,.0,.08),(.15,.02,.18));r=130+6*math.sin(t*5);ball(c,W/2,1120,r,(1,.75,.55),(.9,.2,.1),(1,.3,.15))
    c.save();c.translate(W/2,1120);c.set_source_rgba(1,.8,.6,.5)
    for i in range(4):c.rotate(math.pi/2);c.move_to(-9,0);c.line_to(0,-300);c.line_to(9,0);c.fill()
    c.restore();car(c,130+ease(t/4.6)*260,1610-ease(t/4.6)*110,.4,-.45,t)
def d7(c,t):
    bg(c,(.98,.45,.2),(.75,.12,.25));c.set_source_rgb(.22,.23,.28);c.rectangle(0,1470,W,170);c.fill();c.set_source_rgb(1,.86,.1);x=-160-(t*500)%160
    while x<W:c.rectangle(x+160,1550,90,12);x+=160
    c.fill();car(c,W/2,1500-abs(math.sin(t*9))*8,1.8,0,t)
yrs=lambda km:km/100/24/365.25
assert 160<384400/2400<161 and 170<yrs(149.6e6)<171 and 4900<yrs(4.5e9)<5200 and 45e6<yrs(4.246*9.4607e12)<46e6 and 8.9e6<149.6e6*.06<9e6
main([(3.6,d0,[("WHAT IF YOU COULD",360,92,WHT,0),("DRIVE A CAR",490,110,WHT,.3),("TO SPACE?",650,170,YEL,.8)]),
(5,d1,[("Driving 100 km/h, non-stop",360,76,WHT,0),("Edge of space:",500,90,WHT,1.2),("JUST 1 HOUR!",640,130,YEL,2)]),
(4.4,d2,[("The Moon",360,120,YEL,0),("384,400 km",510,100,WHT,.7),("160 DAYS",670,140,GRN,1.7)]),
(5.4,d3,[("The Sun",340,120,YEL,0),("150 million km",480,96,WHT,.7),("171 YEARS",630,140,RED,1.7),("Leave in 1855, arrive now",800,72,WHT,3)]),
(4.6,d4,[("Fuel for that trip:",380,92,WHT,0),("9 MILLION LITERS",530,110,YEL,1),("(at 6 L per 100 km)",680,66,WHT,1.8)]),
(5.2,d5,[("Neptune",340,120,YEL,0),("~5,000 YEARS",490,120,RED,.9),("You'd have to leave before",660,72,WHT,2.2),("the pyramids were built!",770,80,GRN,2.5)]),
(5,d6,[("The nearest star",340,100,YEL,0),("40 trillion km",480,96,WHT,.8),("46 MILLION",640,140,RED,1.8),("YEARS!",800,140,RED,2.1)]),
(4.4,d7,[("Are we there yet?",380,104,WHT,0),("Where would YOU drive?",540,84,YEL,1.2),("Tell me in the comments!",760,80,GRN,2)])],
"If you could drive to space.mp4",(49,49,58.3,43.7))
