"""Engine for vertical 1080x1920 what-if videos. A video file defines scenes and calls main().
Scene = (seconds, art(c,t), [(caption, y, size, colour, time)]). Keep captions y 320-880, art y 950-1650."""
import cairocffi as C, math, random, subprocess, sys, os, wave
import numpy as np
W,H,FPS=1080,1920,30
YEL=(1,.86,.1);WHT=(1,1,1);RED=(1,.3,.25);GRN=(.35,.9,.4)
clamp=lambda x:max(0.,min(1.,x))
def back(x):
    x=clamp(x);c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def ease(x): x=clamp(x);return x*x*(3-2*x)
def text(c,s,y,size,col=WHT,k=1,x=W/2):
    if k<=0:return
    c.save();c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size)
    xb,_,w,_,_,_=c.text_extents(s)
    if x==W/2 and w>960: size*=960/w;c.set_font_size(size);xb,_,w,_,_,_=c.text_extents(s)
    c.translate(x,y);c.scale(k,k);c.move_to(-w/2-xb,size*.35);c.text_path(s)
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(0,0,0);c.set_line_width(size*.2);c.stroke_preserve()
    c.set_source_rgb(*col);c.fill();c.restore()
def bg(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def stars(c,t,n=170):
    r=random.Random(4)
    for _ in range(n):
        x,y,s,p=r.random()*W,r.random()*H,r.uniform(1,4),r.random()*6
        c.set_source_rgba(1,1,1,.45+.4*math.sin(t*2+p));c.arc(x,y,s,0,7);c.fill()
def ball(c,x,y,r,a,b,glow=None):
    if glow:
        g=C.RadialGradient(x,y,r*.8,x,y,r*1.9);g.add_color_stop_rgba(0,*glow,.6);g.add_color_stop_rgba(1,*glow,0);c.set_source(g);c.arc(x,y,r*1.9,0,7);c.fill()
    g=C.RadialGradient(x-r*.35,y-r*.35,r*.1,x,y,r);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def poly(c,p,col):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.set_source_rgb(*col);c.fill()
def block(c,x,y,w,h,layers=0):
    """paper slab, base centre at x,y"""
    d=w*.28;L,R,T=x-w/2-d/2,x+w/2-d/2,y-h
    poly(c,[(L,T),(L+d,T-d*.6),(R+d,T-d*.6),(R,T)],(1,1,1))
    poly(c,[(R,T),(R+d,T-d*.6),(R+d,y-d*.6),(R,y)],(.66,.7,.78))
    poly(c,[(L,T),(R,T),(R,y),(L,y)],(.9,.92,.96))
    if layers:
        c.set_source_rgba(.45,.5,.6,.55);c.set_line_width(2)
        for i in range(1,layers):
            yy=T+h*i/layers;c.move_to(L,yy);c.line_to(R,yy);c.line_to(R+d,yy-d*.6);c.stroke()
def earth(c,x,y,r):
    ball(c,x,y,r,(.35,.7,1),(.05,.2,.6),(.3,.6,1));c.save();c.arc(x,y,r,0,7);c.clip();c.set_source_rgb(.25,.65,.3)
    for a,b,s in((-.4,-.3,.42),(-.15,.35,.3),(.5,-.1,.36),(.35,.6,.22)):
        c.save();c.translate(x+a*r,y+b*r);c.scale(1,.75);c.arc(0,0,s*r,0,7);c.restore();c.fill()
    c.restore()
def beam(c,x,y0,y1,w):
    g=C.LinearGradient(x-w/2,0,x+w/2,0);g.add_color_stop_rgb(0,1,1,1);g.add_color_stop_rgb(1,.68,.73,.82);c.set_source(g);c.rectangle(x-w/2,y1,w,y0-y1);c.fill()
def label(c,s,x,y,k=1): text(c,s,y,46,WHT,k,x)

S=[]
def draw(i,t):
    d,art,tx=S[i];s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s)
    c.save();z=1+.03*t/d;c.translate(W/2,1200);c.scale(z,z);c.translate(-W/2,-1200);art(c,t);c.restore()
    for a,y,q,col,t0 in tx:
        if t>=t0:text(c,a,y,q,col,.35+.65*back((t-t0+.034)/.28))
    if t<.12:c.set_source_rgba(1,1,1,.45*(1-t/.12)*(i>0));c.paint()
    return s
def audio(out,notes):
    R=44100;T=sum(x[0] for x in S);N=int(T*R);o=np.zeros(N+R);rng=np.random.default_rng(1)
    def add(at,x):
        k=int(at*R);x=x[:max(0,len(o)-k)];o[k:k+len(x)]+=x
    tt=lambda d:np.arange(int(d*R))/R
    a=tt(.25);kick=.5*np.sin(2*np.pi*(45*a+6*(1-np.exp(-a*30))))*np.exp(-a*14)
    a=tt(.05);hat=.06*rng.standard_normal(len(a))*np.exp(-a*90)
    a=tt(.12);pop=.35*np.sin(2*np.pi*(500*a+2500*a*a))*np.exp(-a*32)
    a=tt(.35);bs=lambda f:.16*np.tanh(2*np.sin(2*np.pi*f*a))*np.exp(-a*6)
    b=60/112
    for k in range(int(T/b)):
        add(k*b,kick);add((k+.5)*b,hat);add((k+.5)*b,bs(notes[k//4%4]))
    at=0
    for i,(d,_,tx) in enumerate(S):
        for x in tx:add(at+x[4],pop)
        if 0<i<len(S)-1:
            a=tt(1.5);f=180*2**(a/1.5*(1+i*.25));add(at+.4,.09*np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*a/1.5))
        if i:
            a=tt(.3);add(at-.15,.09*rng.standard_normal(len(a))*np.sin(np.pi*a/.3)**2)
        at+=d
    o=o[:N];o[-R//2:]*=np.linspace(1,0,R//2);o=np.tanh(o*1.2)*.8
    with wave.open(out,"wb") as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype("<i2").tobytes())

def scene_file(i,out):
    p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p".split()+[out+".tmp.mp4"],stdin=subprocess.PIPE)
    for f in range(round(S[i][0]*FPS)):p.stdin.write(bytes(draw(i,f/FPS).get_data()))
    p.stdin.close();assert p.wait()==0;os.replace(out+".tmp.mp4",out)
def main(scenes,out,notes=(55,55,65.4,49)):
    """python3 video.py sheet -> sheet.png preview; python3 video.py render -> out.mp4"""
    from multiprocessing import Pool
    S[:]=scenes
    if sys.argv[1]=="sheet":
        from PIL import Image
        g=Image.new("RGB",(5*400,711*((len(S)+4)//5)))
        for i in range(len(S)):
            draw(i,S[i][0]-.4).write_to_png("t.png");g.paste(Image.open("t.png").convert("RGB").resize((400,711)),(i%5*400,i//5*711))
        g.save("sheet.png");return
    parts=[f"part{i}.mp4" for i in range(len(S))]
    with Pool(2) as p:p.starmap(scene_file,list(enumerate(parts)),1)
    audio("a.wav",notes);open("l.txt","w").write("".join(f"file '{x}'\n" for x in parts))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-i","l.txt","-i","a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
    for x in parts+["a.wav","l.txt"]:os.remove(x)
