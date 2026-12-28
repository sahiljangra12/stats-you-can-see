"""an X-ray picture of a chest, drawn"""
import cairocffi as C,numpy as np,cv2,math
W,H=1500,1800
def lay(f,blur):
    s=C.ImageSurface(C.FORMAT_A8,W,H); c=C.Context(s); c.set_line_cap(C.LINE_CAP_ROUND); f(c); s.flush(); a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,s.get_stride())[:,:W].astype(np.float32)/255; return cv2.GaussianBlur(a,(0,0),blur) if blur else a
def body(c): c.move_to(330,1800); c.curve_to(250,1300,170,900,190,620); c.curve_to(200,420,420,330,620,270); c.line_to(640,0); c.line_to(860,0); c.line_to(880,270); c.curve_to(1080,330,1300,420,1310,620); c.curve_to(1330,900,1250,1300,1170,1800); c.close_path(); c.fill()
def lung(sg):
    def f(c): X=lambda x:750+sg*x; c.move_to(X(95),400); c.curve_to(X(200),250,X(330),380,X(400),640); c.curve_to(X(470),900,X(500),1150,X(480),1370); c.curve_to(X(380),1280,X(230),1250,X(120),1330); c.curve_to(X(140 if sg>0 else 250),1100,X(110 if sg<0 else 260),800,X(95),400); c.fill()
    return f
def ribs(c):
    for sg in(1,-1):
        for i in range(10):
            y=350+i*112; w=300+min(i,6)*34; c.set_line_width(30); X=lambda x:750+sg*x; c.move_to(X(45),y); c.curve_to(X(w*.55),y-70,X(w*1.05),y-10,X(w),y+150); c.curve_to(X(w*.96),y+230,X(w*.7),y+270,X(w*.45),y+300); c.stroke()
def spine(c): [(c.rectangle(700,60+i*98,100,78),c.fill()) for i in range(18)]
def heart(c): c.move_to(700,900); c.curve_to(640,1050,650,1250,700,1330); c.curve_to(880,1380,1080,1330,1060,1230); c.curve_to(1000,1020,860,860,700,900); c.fill()
def clav(c):
    c.set_line_width(34)
    for sg in(1,-1): c.move_to(750+sg*40,400); c.curve_to(750+sg*200,330,750+sg*330,380,750+sg*520,300); c.stroke()
im=.04+.50*lay(body,26); im-=.36*(lay(lung(1),22)+lay(lung(-1),22)); im+=.17*lay(ribs,5)*lay(body,10); im+=.16*lay(spine,9); im+=.30*lay(heart,24); im+=.15*lay(clav,6)
def ves(c):
    r=np.random.default_rng(3)
    for sg in(1,-1):
        for _ in range(60):
            a=r.uniform(-1.1,1.2); x,y=750+sg*150,900; q=9.
            for _ in range(9): c.set_line_width(q); c.move_to(x,y); x+=sg*34*math.cos(a); y+=34*math.sin(a); a+=r.normal(0,.2); c.line_to(x,y); c.stroke(); q*=.8
im+=.10*lay(ves,3)*(lay(lung(1),8)+lay(lung(-1),8)); im+=np.random.default_rng(1).normal(0,.012,(H,W)); im=np.clip(im,0,1)
s=C.ImageSurface(C.FORMAT_A8,W,H); c=C.Context(s); c.select_font_face("Manrope",0,1); c.set_font_size(150); c.move_to(1290,210); c.show_text("L"); c.set_font_size(54); c.move_to(1175,285); c.show_text("HOSP. 2"); s.flush(); t=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,s.get_stride())[:,:W]/255.
im=np.maximum(im,t*.97); v=(im**1.0)[...,None]*np.array([1.0,.94,.84]); cv2.imwrite("tx/xray.png",(v*255).astype(np.uint8))
