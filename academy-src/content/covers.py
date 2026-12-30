"""Card pictures of the nine lessons of December 2026. Each is drawn from the data or the calculation of its lesson."""
import csv,math,random
from pathlib import Path
D=Path(__file__).resolve().parents[2]/"data/academy"
B,R,G,W,S,K="#5aa2ff","#ff7a66","#ffb84a","#f2f2f5","#6d6e78","#4a4b55"
def rows(n): return list(csv.DictReader(open(D/n)))
def line(P,c,w=3,o=1): return f'<path d="M'+"L".join(f"{x:.1f} {y:.1f}" for x,y in P)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" stroke-linecap="round" stroke-linejoin="round"/>'
def dot(x,y,r,c,o=1): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" fill-opacity="{o}"/>'
def text(x,y,t,c="#c9c9cf",s=13,a="middle"): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{s}" fill="{c}" font-family="Datawise,sans-serif">{t}</text>'
def svd():
    """The picture of the lesson, put together again from 2 and 20 layers."""
    A=[[float(v) for v in l] for l in csv.reader(open(D/"picture.csv"))]; n,m=len(A),len(A[0]); f=3; h,w=n//f,m//f
    M=[[sum(A[i*f+a][j*f+b] for a in range(f) for b in range(f))/f/f for j in range(w)] for i in range(h)]; now=[[0]*w for _ in M]; o=[]; c=178/w; y0=125-h*c/2; k=0
    for p,stop in enumerate((2,20)):
        while k<stop:
            v=[1+((j*7+k*3)%5)/9 for j in range(w)]
            for _ in range(60):
                u=[sum(a*b for a,b in zip(r,v)) for r in M]; z=math.sqrt(sum(x*x for x in u)) or 1; u=[x/z for x in u]; v=[sum(M[i][j]*u[i] for i in range(h)) for j in range(w)]
                s=math.sqrt(sum(x*x for x in v)) or 1; q=v; v=[x/s for x in v]
            for i in range(h):
                for j in range(w): t=u[i]*q[j]; M[i][j]-=t; now[i][j]+=t
            k+=1
        L={}; x0=16+p*190
        for i in range(h):
            j=0
            while j<w:
                g=max(0,min(9,int(now[i][j]/25.6))); e=j
                while e<w and max(0,min(9,int(now[i][e]/25.6)))==g: e+=1
                L.setdefault(g,[]).append(f"M{x0+j*c:.1f} {y0+i*c:.1f}h{(e-j)*c+.15:.1f}v{c+.15:.1f}h-{(e-j)*c+.15:.1f}z"); j=e
        o+=[f'<path shape-rendering="crispEdges" fill="#{int(22+g*24):02x}{int(22+g*24):02x}{int(25+g*24):02x}" d="{"".join(d)}"/>' for g,d in sorted(L.items())]; o.append(text(x0+89,y0+h*c+24,("2 layers","20 layers")[p]))
    return o
def walk():
    """A random walk that visits a hill in proportion to its height."""
    r=random.Random(11); f=lambda x:math.exp(-(x+1.1)**2/.7)+.62*math.exp(-(x-1.5)**2/.32); x=0; H=[0]*44; T=[]
    for k in range(9000):
        y=x+r.gauss(0,1.1)
        if r.random()<f(y)/f(x): x=y
        if -3.3<x<3.3: H[int((x+3.3)/.15)]+=1
        if k<26: T.append((200+x*52,222-k*.0-0))
    m=max(H); o=[f'<rect x="{200-3.3*52+i*7.8:.1f}" y="{212-v/m*165:.1f}" width="6.4" height="{v/m*165:.1f}" rx="1.5" fill="{B}" fill-opacity=".75"/>' for i,v in enumerate(H) if v]
    return o+[line([(200+(-3.3+q*.06)*52,212-f(-3.3+q*.06)*165) for q in range(111)],G,3.2),f'<path d="M28 212H372" stroke="{S}" stroke-width="1.5"/>']
def did():
    d=rows("donors.csv"); o=[]; Y=lambda v:225-v*250; X=lambda q:52+(q-1)*59; A={}
    for z in d: A.setdefault(z["state"],[]).append((int(z["quarter"]),float(z["signed_up"])))
    o.append(f'<path d="M{X(3.5):.0f} 24V226" stroke="{S}" stroke-width="1.5" stroke-dasharray="5 6"/>')
    for s,P in A.items():
        if s!="California": o.append(line([(X(q),Y(v)) for q,v in P],W,1.2,.24))
    P=[(X(q),Y(v)) for q,v in A["California"]]; return o+[line(P,R,4)]+[dot(x,y,4.6,R) for x,y in P]
def digits():
    """0.1 + 0.2 and 0.3 as the machine keeps them: 52 binary places after the leading 1."""
    import struct; o=[]
    for k,v in enumerate((.1+.2,.3)):
        b=format(struct.unpack(">Q",struct.pack(">d",v))[0],"064b")[12:]; c=format(struct.unpack(">Q",struct.pack(">d",(.3,.1+.2)[k]))[0],"064b")[12:]; y0=56+k*96; o.append(text(24,y0-12,("0.1 + 0.2","0.3")[k],W,14,"start"))
        for j,q in enumerate(b): x=24+(j%26)*13.6; y=y0+(j//26)*22; col=R if q!=c[j] else B; o.append(f'<rect x="{x:.1f}" y="{y}" width="11" height="17" rx="3" fill="{col if q=="1" else "none"}" stroke="{col if q!=c[j] else K}" stroke-width="{2 if q!=c[j] else 1.2}"/>')
    return o
def forest():
    """Many weak trees, each with one split of its own, and their vote."""
    r=random.Random(8); o=[]; P=[]
    for _ in range(150): x,y=r.uniform(-1,1),r.uniform(-1,1); P.append((x,y,(x*x+y*y<.5)!=(r.random()<.06)))
    for x,y,s in P: o.append(dot(200+x*168,125+y*100,3.4,G if s else B,.9))
    for _ in range(26):
        t=[p for p in r.sample(P,50)]; a=r.randrange(2); best=None
        for c in [i/10-.9 for i in range(19)]:
            L=[p[2] for p in t if p[a]<c]; Q=[p[2] for p in t if p[a]>=c]; g=sum(len(z)*(sum(z)/len(z))*(1-sum(z)/len(z)) for z in (L,Q) if z)
            if best is None or g<best[0]: best=(g,c)
        c=best[1]+r.uniform(-.03,.03); o.append(f'<path d="{f"M{200+c*168:.1f} 20V230" if a==0 else f"M28 {125+c*100:.1f}H372"}" stroke="{W}" stroke-width="1.2" stroke-opacity=".32"/>')
    return o
# Directions from the arrows of the lesson, pressed flat; labels moved apart so that they can be read.
WORDS=[('mother', 324, 118, 'family'), ('uncle', 320, 152, 'family'), ('bread', 158, 30, 'food'), ('wine', 150, 50, 'food'), ('butter', 183, 68, 'food'), ('red', 128, 134, 'colour'), ('green', 120, 108, 'colour'), ('ship', 145, 218, 'sea'), ('whale', 152, 206, 'sea')]
def words():
    C=dict(zip(sorted({w[3] for w in WORDS}),(G,B,R,W,"#7ad1a8")))
    return [f'<path d="M200 125L{x} {y}" stroke="{C[g]}" stroke-width="1.6" stroke-opacity=".45"/>'+dot(x,y,3.6,C[g])+text(x+(7 if x>=200 else -7),y+4.5,w,C[g],13,"start" if x>=200 else "end") for w,x,y,g in WORDS]
def people():
    """500 people of the census. Gold: the only one with this state, age, sex and status."""
    from collections import Counter
    P=[tuple(z.values()) for z in rows("census.csv")]; n=Counter(P)
    return [f'<path stroke="{c}" stroke-width="7.2" stroke-linecap="round" d="'+"".join(f"M{28+(i%25)*14.35:.1f} {26+(i//25)*10.4:.1f}h0" for i,p in enumerate(P) if (n[p]==1)==u)+'"/>' for u,c in ((True,G),(False,K))]
def warm():
    """As in the lesson: pushes and temperature against their first 30 years, a sea of 8, and the feedback that fits best."""
    d=rows("climate.csv"); X=lambda i:26+i*2.5; Y=lambda v:176-v*112; obs=[float(z["temperature"]) for z in d]; o=[line([(X(i),Y(v)) for i,v in enumerate(obs)],W,1.6,.6)]
    def run(p,l):
        T,P=0,[]; m=sum(p[:30])/30
        for v in p: T+=(v-m-l*T)/8; P.append(T)
        m=sum(P[:30])/30; return [v-m for v in P]
    for keys,c in ((("volcanoes","sun"),B),(("human","volcanoes","sun"),R)):
        p=[sum(float(z[k]) for k in keys) for z in d]; best=min((run(p,.3+q*.05) for q in range(75)),key=lambda P:sum((a-b)**2 for a,b in zip(P,obs))); o.append(line([(X(i),Y(v)) for i,v in enumerate(best)],c,3.2))
    return o
def orbit():
    """An ellipse that turns a little with every trip, much too much here so that one can see it."""
    o=[]; a,e=100,.5
    for k in range(7):
        t0=k*.2-2.5; P=[]
        for q in range(73): t=q/72*2*math.pi; r=a*(1-e*e)/(1+e*math.cos(t)); P.append((200+r*math.cos(t+t0)*1.0,88+r*math.sin(t+t0)*.88))
        o.append(line(P,G if k==6 else B,3 if k==6 else 1.5,1 if k==6 else .3+k*.08))
        if k==6: o.append(dot(*P[14],6,W))
    return o+[dot(200,88,11,G)]
def cards():
    o=[]
    for j,t in enumerate("AK47"): c=j in (0,3); x=26+j*90; o.append(f'<rect x="{x}" y="66" width="78" height="118" rx="12" fill="{G if c else K}" fill-opacity="{1 if c else .55}"/>'+text(x+39,142,t,"#101114" if c else W,48))
    return o
def angles(): return [dot(97+a*34,228-b*34-10,12.5,(B,G)[max(a,b)%2],.95) for a in range(7) for b in range(7) if max(a,b)<7 and b<6.5]
def pairing():
    f=[2,0,3,1]; return [f'<path d="M96 {43+i*54}C200 {43+i*54} 200 {43+v*54} 300 {43+v*54}" fill="none" stroke="{(B,R,G,W)[i]}" stroke-width="3.4"/>'+dot(88,43+i*54,14,(B,R,G,W)[i])+f'<rect x="300" y="{29+v*54}" width="28" height="28" rx="7" fill="{(B,R,G,W)[i]}"/>' for i,v in enumerate(f)]
def bridges():
    P=dict(n=(130,36),i=(130,125),s=(130,214),e=(320,125)); L=[("n","i",-34),("n","i",34),("s","i",-34),("s","i",34),("n","e",0),("s","e",0),("i","e",0)]
    return [f'<path d="M{P[a][0]} {P[a][1]}Q{(P[a][0]+P[b][0])/2+q} {(P[a][1]+P[b][1])/2} {P[b][0]} {P[b][1]}" fill="none" stroke="{B}" stroke-width="4"/>' for a,b,q in L]+[dot(*P[k],17,G)+text(P[k][0],P[k][1]+6,t,"#101114",17) for k,t in dict(n=3,i=5,s=3,e=3).items()]
def moved():
    f=lambda x,y:(200+(x*1.0+y*.7)*42,125-(x*.25+y*1.05)*42); o=[line([f(a,-5),f(a,5)],B,1.3,.5) for a in range(-6,7)]+[line([f(-7,a),f(7,a)],B,1.3,.5) for a in range(-5,6)]
    return o+[f'<path d="M'+"L".join(f"{x:.1f} {y:.1f}" for x,y in (f(0,0),f(1.6,0),f(1.6,1.6),f(0,1.6)))+f'z" fill="{B}" fill-opacity=".35"/>',line([f(0,0),f(1.6,0)],R,5),line([f(0,0),f(0,1.6)],G,5)]
def zoom():
    f=lambda x:210-150*(x/320)**2; g=lambda x,a:f(a)+(f(a+1)-f(a-1))/2*(x-a); X=range(0,325,8)
    return [line([(40+x,f(x)) for x in X],B,4.5)]+[line([(40+x,f(170)+(f(b)-f(170))/(b-170)*(x-170)) for x in (60,320)],c,2.4,o) for b,c,o in ((300,S,.7),(235,S,.95))]+[line([(40+x,g(x,170)) for x in (60,320)],R,4),dot(340,f(300),6,S),dot(275,f(235),6,S),dot(210,f(170),9.5,G)]
def quartet():
    x=[10,8,13,9,11,14,6,4,12,7,5]; Y=[[8.04,6.95,7.58,8.81,8.33,9.96,7.24,4.26,10.84,4.82,5.68],[9.14,8.14,8.74,8.77,9.26,8.10,6.13,3.10,9.13,7.26,4.74],[7.46,6.77,12.74,7.11,7.81,8.84,6.08,5.39,8.15,6.42,5.73],[6.58,5.76,7.71,8.84,8.47,7.04,5.25,12.50,5.56,7.91,6.89]]; o=[]
    for i,(y,c) in enumerate(zip(Y,(B,G,R,W))):
        ox,oy=52+i%2*165,112+i//2*112; o.append(line([(ox,oy-(3+.5*3-2)*8),(ox+130,oy-(3+.5*20-2)*8)],K,2)); o+=[dot(ox+(u-3)*7.6,oy-(v-2)*8,4.2,c) for u,v in zip(x if i<3 else [8]*7+[19]+[8]*3,y)]
    return o
def seamap():
    p=[[math.exp(-((x-5)**2+(y-2)**2)/6) for x in range(9)] for y in range(6)]
    for _ in range(9): a,b=max(((x,y) for y in range(6) for x in range(9)),key=lambda q:p[q[1]][q[0]]); p[b][a]*=.3
    return [f'<rect x="{25+x*39}" y="{9+y*39}" width="36" height="36" rx="7" fill="{B}" fill-opacity="{.08+.92*v**.6:.2f}"/>' for y,r in enumerate(p) for x,v in enumerate(r)]+[dot(43+5*39,27+2*39,5,G)]
def path():
    W_=[(60,215),(60,120),(130,120),(130,45),(235,45),(235,165),(165,165),(165,215),(330,215),(330,100)]
    return [line(W_,K,26),line(W_,B,4),f'<rect x="312" y="82" width="36" height="36" rx="9" fill="{G}"/>',dot(235,110,15,R),dot(235,117,4.5,"#101114")]
def flash(): return [f'<rect x="{x-24}" y="{y}" width="48" height="7" rx="3.5" fill="{c}"/>' for x,y,c in ((70,40,S),(70,205,S),(150,205,B),(245,40,B),(340,205,B))]+[line([(70,203),(70,49)],G,5),line([(150,203),(245,49),(340,203)],G,5)]
def machines():
    import random; r=random.Random(3); o=[]; H=[0]*13
    for _ in range(330): H[sum(r.random()<.5 for _ in range(12))]+=1
    for i in range(8): o+=[dot(200+(j-i/2)*26,20+i*15,2.6,K) for j in range(i+1)]
    for i,n in enumerate(H): o+=[dot(200+(i-6)*26,232-q*8.6,3.9,G if i in(5,6,7) else B) for q in range(round(n/6))]
    return o
def downhill():
    o=[f'<ellipse cx="236" cy="142" rx="{34+i*27}" ry="{13+i*15}" fill="none" stroke="{B}" stroke-width="1.7" stroke-opacity="{.9-i*.11:.2f}" transform="rotate(-18 236 142)"/>' for i in range(7)]; W_=[(58,46),(104,120),(158,104),(190,143),(216,136),(236,142)]
    return o+[line(W_,G,3.6)]+[dot(x,y,5,G) for x,y in W_[:-1]]+[dot(*W_[-1],9.5,R)]
def doors():
    o=[]
    for x,n,c in ((62,100,R),(222,39,B)): o+=[f'<path d="M{x} 226V74a58 52 0 0 1 116 0V226" fill="none" stroke="{S}" stroke-width="3"/>']+[dot(x+13+i%10*10,216-i//10*10,3.3,c if i<n/10 else K) for i in range(100)]
    return o+[text(120,46,"9.9%",R,20),text(280,46,"3.9%",B,20)]
def digits1():
    n=[68,37,29,19,24,16,9,9,7]; L_=[math.log10(1+1/d)*218 for d in range(1,10)]; X=lambda i:42+i*39.5; o=[f'<rect x="{X(i)-14}" y="{214-v*2.65:.1f}" width="28" height="{v*2.65:.1f}" rx="5" fill="{B}" fill-opacity="{1-.07*i:.2f}"/>'+text(X(i),236,str(i+1),S,15) for i,v in enumerate(n)]
    return o+[line([(X(i),214-v*2.65) for i,v in enumerate(L_)],G,2)]+[dot(X(i),214-v*2.65,4.6,G) for i,v in enumerate(L_)]
def loaves():
    D=[96,88,92,99,118,146,78,101,90,97,98,113,139,82]; Q=[104,96,99,104,119,149,84]*2; o=[]
    for i,(d,q) in enumerate(zip(D,Q)): x=24+i*25.6; s=min(d,q); o.append(f'<rect x="{x:.1f}" y="{228-s*1.35:.1f}" width="20" height="{s*1.35:.1f}" rx="4" fill="{B}"/>'); o.append(f'<rect x="{x:.1f}" y="{228-q*1.35:.1f}" width="20" height="{(q-d)*1.35:.1f}" rx="3" fill="{G}" fill-opacity=".9"/>') if q>d else None
    return o
def funnel():
    import random; r=random.Random(5); f=lambda x:92/(1+x*.075)**.5; o=[line([(30+i*4,125-f(i)) for i in range(86)],G,2),line([(30+i*4,125+f(i)) for i in range(86)],G,2),line([(30,125),(374,125)],K,2)]
    for _ in range(230): x=min(84,abs(r.gauss(0,30))); s=f(x)/2; y=r.gauss(0,1)*s; o.append(dot(30+x*4,max(14,min(236,125+y)),3.4,R if abs(y)>2*s else B,.85))
    return o
def horse():
    o=[]
    for j,(k,m) in enumerate([(41,42),(4,49),(29,31),(3,31)]): x=58+j*94; h=k/m*170; o+=[f'<rect x="{x-29}" y="34" width="58" height="170" rx="9" fill="{K}" fill-opacity=".35"/>',f'<rect x="{x-29}" y="{204-h:.1f}" width="58" height="{h:.1f}" rx="9" fill="{(B,R)[j%2]}"/>',text(x,228,("knows","does not")[j%2],S,14)]
    return o
def gaps():
    import random; r=random.Random(8); o=[]
    for i in range(70):
        a=r.gauss(0,1); b=.8*a+.6*r.gauss(0,1); x,y=200+a*68,125-b*42
        if 12<x<388 and 12<y<238: o+=[dot(x,y,5.2,B,.9)] if a<.35 else [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{S}" stroke-width="1.4" stroke-opacity=".6"/>',dot(x,146,5,G)]
    return o
def coasts():
    f=lambda P,c,d:f'<path d="M'+"L".join(f"{212+a*2.05+d:.1f} {105-b*2.05:.1f}" for a,b in P)+f'z" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/>'
    return [f(SA_,R,-18),f(AF_,B,22)]
def streets():
    o=[]; A=(0,2,4,5)
    for i in range(7):
        y=20+i*31; c=(R if i==4 else G) if i in A else K; o+=[f'<rect x="28" y="{y}" width="344" height="24" rx="6" fill="{K}" fill-opacity=".3"/>',f'<rect x="196" y="{y+3}" width="172" height="18" rx="5" fill="{c}" fill-opacity="{1 if i in A else .5}"/>',text(40,y+17,"Ada" if i in A else {1:"Emil",3:"Noor",6:"Emil"}[i],W,14,"start")]
        if i in A: o.append(text(206,y+16.5,"Mill Street 4" if i==4 else "Garden Lane 2",W if i==4 else "#101114",13,"start"))
    return o
SA_=[[-77.4, 8.7], [-75.7, 9.4], [-74.9, 11.1], [-73.4, 11.2], [-71.8, 12.4], [-71.3, 11.8], [-71.6, 11.0], [-71.7, 9.1], [-71.4, 10.2], [-70.3, 11.8], [-68.9, 11.4], [-67.3, 10.5], [-64.9, 10.1], [-63.1, 10.7], [-62.4, 9.9], [-60.7, 8.6], [-59.1, 8.0], [-58.1, 6.8], [-55.9, 5.8], [-54.0, 5.8], [-51.8, 4.6], [-51.1, 3.6], [-49.9, 1.0], [-48.6, -0.2], [-46.6, -0.9], [-44.6, -2.7], [-40.0, -2.9], [-36.5, -5.1], [-34.9, -6.7], [-35.6, -9.6], [-38.4, -13.0], [-38.9, -15.7], [-39.6, -18.3], [-40.9, -21.9], [-43.1, -23.0], [-46.5, -24.1], [-48.6, -26.6], [-48.9, -28.7], [-51.6, -31.8], [-53.4, -33.8], [-55.7, -34.8], [-57.8, -34.5], [-57.2, -35.3], [-56.8, -36.9], [-61.2, -38.9], [-62.3, -40.2], [-63.8, -41.2], [-65.0, -42.1], [-63.5, -42.6], [-65.3, -44.5], [-67.3, -45.6], [-65.6, -47.2], [-67.8, -49.9], [-68.8, -51.8], [-69.5, -52.3], [-71.0, -53.8], [-73.7, -52.8], [-75.0, -51.0], [-75.2, -47.7], [-74.7, -45.8], [-72.7, -42.4], [-74.3, -43.2], [-73.2, -39.3], [-73.2, -37.1], [-71.4, -32.4], [-71.5, -28.9], [-70.4, -23.6], [-70.4, -18.3], [-73.4, -16.4], [-76.4, -13.8], [-78.1, -10.4], [-79.8, -7.2], [-80.9, -5.7], [-80.3, -3.4], [-80.4, -2.7], [-80.9, -1.1], [-80.0, 0.4], [-78.9, 1.4], [-78.7, 2.3], [-77.5, 3.3], [-77.3, 4.7], [-77.5, 6.7]]
AF_=[[32.4, 29.9], [33.3, 27.7], [34.8, 25.0], [35.5, 23.1], [37.2, 21.0], [37.5, 18.6], [39.0, 16.8], [41.2, 14.5], [42.6, 13.0], [43.3, 12.0], [43.5, 11.3], [44.6, 10.4], [47.5, 11.1], [48.9, 11.4], [50.3, 11.7], [51.1, 11.7], [50.8, 10.3], [49.5, 6.8], [46.6, 2.9], [43.1, 0.3], [41.6, -1.7], [40.3, -2.6], [39.6, -4.3], [38.8, -6.5], [39.2, -7.7], [39.5, -9.1], [40.5, -10.8], [40.6, -14.2], [40.1, -16.1], [37.4, -17.6], [35.2, -19.6], [35.2, -21.3], [35.6, -22.1], [35.6, -23.7], [34.2, -24.8], [32.7, -26.1], [32.6, -27.5], [31.5, -29.3], [30.6, -30.4], [28.2, -32.8], [25.9, -33.7], [24.7, -34.0], [22.6, -33.9], [20.1, -34.8], [18.9, -34.4], [18.2, -33.9], [18.2, -32.4], [17.1, -29.9], [15.6, -27.8], [14.7, -25.4], [14.3, -22.1], [12.8, -19.7], [11.7, -17.3], [12.1, -14.9], [12.7, -13.1], [13.7, -11.3], [13.1, -9.8], [13.2, -8.6], [12.2, -6.3], [11.9, -5.0], [9.4, -2.1], [9.0, -0.5], [9.3, 1.2], [9.4, 3.7], [8.5, 4.5], [7.1, 4.5], [5.4, 4.9], [3.6, 6.3], [1.1, 5.9], [-2.0, 4.7], [-4.0, 5.2], [-6.5, 4.7], [-8.0, 4.4], [-10.8, 6.1], [-12.4, 7.3], [-13.2, 8.9], [-14.3, 10.0], [-14.8, 10.9], [-16.1, 11.5], [-16.6, 12.2], [-16.7, 13.6], [-17.2, 14.9], [-16.6, 16.7], [-16.3, 19.1], [-16.5, 20.6], [-17.0, 21.9], [-16.3, 23.0], [-15.1, 24.5], [-14.4, 26.3], [-12.6, 28.0], [-10.4, 29.1], [-9.4, 32.0], [-7.7, 33.7], [-5.9, 35.8], [-3.6, 35.4], [-1.2, 35.7], [1.5, 36.6], [5.3, 36.7], [7.7, 36.9], [10.2, 37.2], [11.1, 36.9], [10.9, 35.7], [10.3, 33.8], [11.5, 33.1], [13.9, 32.7], [16.6, 31.2], [19.6, 30.5], [20.1, 32.2], [22.9, 32.6], [23.9, 32.0], [26.5, 31.6], [28.9, 30.9], [31.0, 31.6], [32.2, 31.3]]
def fences():
    import random; r=random.Random(7); o=[line([(200,14),(200,236)],K,2)]
    for i in range(17): x=200+r.gauss(0,1)*24; hit=abs(x-200)<47; c=B if hit else R; o+=[line([(x-47,24+i*12.6),(x+47,24+i*12.6)],c,3.4),dot(x,24+i*12.6,4.6,c)]
    return o+[line([(330,40),(344,40)],R,3.4),line([(330,128),(344,128)],R,3.4),line([(330,216),(344,216)],R,3.4)]+[dot(337,y,5,R) for y in(40,128,216)]
def bedside():
    o=[line([(200,20),(200,205)],K,1.4)]
    for x0,n,c in((100,2,R),(300,27,B)):
        k=1 if n==2 else 6
        for i in range(n): r=i//6; m=2 if n==2 else min(6,n-r*6); o.append(dot(x0+(i%6-(m-1)/2)*25,(112 if n==2 else 60+r*25),9.5,c))
        o+=[text(x0,206,f"{n} of 649",W,17)]
    return o+[text(100,230,"with lung cancer",S,13),text(300,230,"other patients",S,13)]
def noise():
    import random; r=random.Random(3); o=[]; V=[r.gauss(0,1) for _ in range(420)]; T=sorted(range(420),key=lambda i:-abs(V[i]))[:10]
    for i,v in enumerate(V): h=i in T; o.append(dot(200+v*50,20+(i*.61803)%1*130,6 if h else 3,G if h else B,1 if h else .45))
    return o+[f'<rect x="40" y="172" width="320" height="20" rx="6" fill="{K}" fill-opacity=".4"/>',f'<rect x="40" y="172" width="288" height="20" rx="6" fill="{B}"/>',f'<rect x="40" y="206" width="320" height="20" rx="6" fill="{K}" fill-opacity=".4"/>',f'<rect x="40" y="206" width="160" height="20" rx="6" fill="{R}"/>']
def cutaxis():
    o=[line([(200,20),(200,230)],K,1.4)]
    for x0,s in((20,0),(214,48)):
        o.append(line([(x0+6,206),(x0+160,206)],S,2))
        for i,(v,c) in enumerate(((50,B),(54,R))): h=(v-s)/(54-s)*156; o+=[f'<rect x="{x0+20+i*70}" y="{206-h:.1f}" width="54" height="{h:.1f}" rx="5" fill="{c}"/>',text(x0+47+i*70,228,str(v),W,14)]
    return o
def corners():
    X=lambda x:44+x*25; Y=lambda y:224-y*17; P=[(0,12.2),(0,9),(4,3),(4.5,2.5),(12,0),(13.6,0),(13.6,12.2)]; o=[f'<path d="M'+"L".join(f"{X(a):.1f} {Y(b):.1f}" for a,b in P)+f'z" fill="{B}" fill-opacity=".2"/>',line([(X(a),Y(b)) for a,b in P[1:5]],B,4),line([(X(0),Y(5.5)),(X(8.25),Y(0))],G,3),line([(44,20),(44,224),(384,224)],K,2)]
    return o+[dot(X(a),Y(b),6,B) for a,b in P[1:5]]+[dot(X(4.5),Y(2.5),10,G)]
def cups():
    o=[]
    for i in range(8):
        x=62+i%4*92; y=78+i//4*92; m=i in(1,2,4,7); c=G if m else B
        o+=[f'<path d="M{x-28} {y-14}h56c0 26-12 40-28 40s-28-14-28-40z" fill="{c}" fill-opacity=".85"/>',f'<path d="M{x+27} {y-8}c16-2 16 18 -2 18" fill="none" stroke="{c}" stroke-width="4"/>',f'<path d="M{x-34} {y+31}h68" stroke="{K}" stroke-width="4" stroke-linecap="round"/>']
    return o+[text(200,236,"1 of 70",W,16)]
def envelopes():
    o=[]
    for i in range(12):
        x=44+i%6*54; y=44+i//6*52; c=G if i==4 else S; o+=[f'<rect x="{x}" y="{y}" width="44" height="32" rx="3" fill="{c}" fill-opacity="{.95 if i==4 else .55}"/>',f'<path d="M{x} {y+2}l22 17l22-17" fill="none" stroke="#17181c" stroke-width="2"/>']
    for j,(n,m,c) in enumerate(((55,4,B),(52,14,B))): o+=[dot(42+j*172+i%14*11,172+i//14*13,4.2,R if i<m else c,1 if i<m else .55) for i in range(n)]
    return o+[text(113,238,"4 of 55",W,14),text(285,238,"14 of 52",W,14)]
def chain():
    import hashlib; o=[]; h=""
    for i in range(4):
        h=hashlib.sha1(f"datawise {i} {h}".encode()).hexdigest(); x=28+i*92; bad=i>1; c=R if bad else B
        o+=[f'<rect x="{x}" y="46" width="68" height="68" rx="8" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-width="2.5"/>',text(x+34,144,h[:7],c,13)]+[line([(x+14,64+q*11),(x+14+(int(h[q],16)%8+3)*4,64+q*11)],c,3.4) for q in range(4)]
        if i: o.append(line([(x-22,80),(x-4,80)],S,3))
    return o+[f'<rect x="28" y="176" width="{344*p/100:.0f}" height="{h_}" rx="5" fill="{c}" fill-opacity="{a}"/>' for p,h_,c,a in((100,18,K,.6),(26,18,B,1))]+[text(200,222,"26 of 100 programs still run",W,14)]
def wavemap():
    import random; r=random.Random(4); o=[]; P=[(r.uniform(-1,1),r.uniform(-1,1)) for _ in range(150)]; f=lambda x:.45*math.sin(3*x); X=lambda x:200+x*180; Y=lambda y:125-y*108
    w=[(X(-1+i/30),Y(f(-1+i/30))) for i in range(61)]; o.append(line(w,W,3))
    for x,y in P: t=(y>f(x))!=(r.random()<.15); o.append(dot(X(x),Y(y),4.6,R if t else B,.95))
    return o
def drawers():
    C=dict(zip("abcdefghijklmnopqrstuvwxyz",[17027,3238,5472,7836,27684,4574,3534,12133,13188,136,1666,8273,5170,14184,16743,3720,385,12668,15132,20645,5496,2010,5349,704,3868,175])); o=[]
    for i,(c,n) in enumerate(sorted(C.items(),key=lambda t:-t[1])[:13]): x=24+i*27.6; h=n/27684*170; o+=[f'<rect x="{x:.1f}" y="{206-h:.1f}" width="20" height="{h:.1f}" rx="4" fill="{G if i==0 else B}" fill-opacity="{1 if i==0 else .8}"/>',text(x+10,228,c,W,15)]
    return o
def lakehill():
    from math import lgamma; c=lambda n,k:lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1); f=lambda N:c(100,8)+c(N-100,72)-c(N,80); T=f(1000); X=lambda N:30+N/3000*340; o=[]
    o.append(line([(X(N),160-118*math.exp(f(N)-T)) for N in range(180,3001,20)],B,5)); o.append(line([(X(1000),30),(X(1000),160)],G,3)); o.append(line([(30,160),(370,160)],K,2.5))
    for i in range(20):
        x,y=44+i%10*34,188+i//10*30; m=i in(4,13); q=R if m else S; o+=[f'<ellipse cx="{x}" cy="{y}" rx="10" ry="5" fill="{q}"/>',f'<path d="M{x+8} {y}l8-5v10z" fill="{q}"/>']
    return o
def tracks():
    L=lambda s:[(200+s*22+0*t,236-t) for t in range(0,90,6)]; C=lambda s,d:[(200+s*22*(1-.35*u)+d*150*u*u,146-120*u) for u in[i/20 for i in range(21)]]; o=[]
    for d,q,op in((-1,G,1),(1,K,.45)):
        for s in(-1,1): o.append(f'<g opacity="{op}">'+line(C(s,d),q,5)+'</g>')
    return o+[line(L(s),S,5) for s in(-1,1)]+[line([(166,232-i*17),(234,232-i*17)],K,5) for i in range(6)]+[text(200,40,"one train",W,17)]
def mutgrid():
    A=(5,6,18,65,30,30); o=[]; M=["100000","010000","001000","000100","000010","010010","000100","000001","000001","000001","001000","100000"]
    for i,r in enumerate(M):
        for j,v in enumerate(r): o.append(f'<rect x="{62+j*47}" y="{18+i*17.4:.1f}" width="42" height="13" rx="3" fill="{G if v=="1" else S}" fill-opacity="{1 if v=="1" else .28}"/>')
    return o
def climb():
    import random; r=random.Random(7); n=400; V=[0]*(2*n); T=[r.random()<.5 for _ in V]; P=[]; o=[]
    for k in range(1,181):
        g=[r.random()<.5 for _ in V]
        if sum(a==b for a,b in zip(g[:n],T))>n/2: V=[v+(1 if a else -1) for v,a in zip(V,g)]
        if k%6==0: h=[(v>0)==t if v else .5 for v,t in zip(V,T)]; P.append((k,sum(h[:n])/n,sum(h[n:])/n))
    X=lambda k:34+k/180*336; Y=lambda v:206-(v-.5)*560
    return [line([(34,206),(370,206)],K,2.5),line([(X(k),Y(a)) for k,a,_ in P],R,5),line([(X(k),Y(b)) for k,_,b in P],B,5),text(250,38,"the list",R,16),text(270,236,"the truth",B,16)]
def cogs():
    def cog(x,y,z,m,q,ph=0):
        r=z*m/2; D=[]; w=2*math.pi/z
        for i in range(z):
            for d,k in((-.30,-1.1),(-.18,.55),(-.08,.95),(.08,.95),(.18,.55),(.30,-1.1)): a=ph+i*w+d*w; D.append(f"{x+(r+k*m)*math.cos(a):.1f} {y+(r+k*m)*math.sin(a):.1f}")
        return f'<path d="M{"L".join(D)}z" fill="{q}" fill-opacity=".9"/>'+f'<circle cx="{x}" cy="{y}" r="{r*.42:.1f}" fill="#17181c"/>'+f'<circle cx="{x}" cy="{y}" r="{r*.12:.1f}" fill="{q}"/>'
    return [cog(100,140,20,7.2,B),cog(100+72+43.2+1,140,12,7.2,G,math.pi/12),cog(100+72+43.2+1+43.2+57.6+1,140,16,7.2,R,math.pi/16),line([(330,34),(70,34)],G,4),line([(84,24),(68,34),(84,44)],G,4)]
def archer():
    import random; r=random.Random(4); o=[]
    for x in(108,292): o+=[f'<circle cx="{x}" cy="122" r="{q}" fill="{c}" fill-opacity="{a}"/>' for q,c,a in((80,S,.35),(60,B,.45),(40,R,.6),(20,G,.9))]
    o+=[dot(74+r.gauss(0,5),86+r.gauss(0,5),5,W) for _ in range(9)]; o+=[dot(292+46*math.cos(a)*q,122+46*math.sin(a)*q,5,W) for a,q in((.3,1.3),(1,.7),(1.7,1.2),(2.5,.9),(3.3,1.4),(4,.6),(4.7,1.25),(5.4,1),(6,.8))]
    return o
def pairs():
    import random; r=random.Random(9); T=[(r.gauss(230,52),r.gauss(92,34)) for _ in range(15)]; C=[(r.gauss(170,66),r.gauss(150,42)) for _ in range(60)]; o=[]; u=set()
    for a in T: j=min((i for i in range(60) if i not in u),key=lambda i:math.dist(a,C[i])); u.add(j); o.append(line([a,C[j]],"#3ecf8e",3))
    return o+[dot(x,y,6.5,B,1 if i in u else .25) for i,(x,y) in enumerate(C)]+[dot(x,y,7,G) for x,y in T]
def board8():
    o=[]
    for k in range(64):
        i,j=k%8,k//8; x,y=92+i*27,17+j*27; q=min(1,k/40); o.append(f'<rect x="{x}" y="{y}" width="26" height="26" fill="{K if (i+j)%2 else S}" fill-opacity=".5"/>'); o.append(dot(x+13,y+13,1.4+11.6*q**.8,G,.35+.65*min(1,k/12+.3)))
    return o
def percent():
    o=[]; f=lambda p:1/(1+math.exp(-(math.log(p/(1-p)))/2.5)); 
    for i in range(10): p=(i+.5)/10; h=f(p)*180; o.append(f'<rect x="{62+i*28}" y="{212-h:.1f}" width="22" height="{h:.1f}" rx="4" fill="{B}" fill-opacity=".85"/>')
    return o+[line([(59,212),(339,32)],G,4),line([(54,212),(346,212)],K,2.5)]
def eight():
    o=[f'<rect x="101" y="26" width="198" height="198" rx="12" fill="none" stroke="{S}" stroke-width="6"/>']
    for i,c in enumerate("12345687"):
        x,y=108+i%3*62,33+i//3*62; hot=c in"78"; o+=[f'<rect x="{x}" y="{y}" width="58" height="58" rx="7" fill="{R if hot else B}" fill-opacity="{1 if hot else .8}"/>',text(x+29,y+41,c,W,34)]
    return o
def fishes():
    o=[]; P=lambda f,ph,A,y0:[(40+i*3.2,y0-A*math.sin(i*.105+ph)-A*.35*math.sin(2*(i*.105+ph))) for i in range(101)]
    o+=[line(P(0,0,52,118),B,6),line(P(0,-1.25,34,158),R,6)]
    for x,y,c,s in((158,58,B,1),(214,66,B,1),(330,60,B,1),(140,204,R,1.7),(280,206,R,1.7)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{13*s}" ry="{6*s}" fill="{c}"/>'); o.append(f'<path d="M{x-11*s} {y}l{-9*s} {-6*s}v{12*s}z" fill="{c}"/>')
    return o
def rivers():
    import random; r=random.Random(5); o=[]; v=0; Y=[]
    for i in range(60): v=.82*v+r.gauss(0,1); Y.append(v)
    m=sum(Y)/60; o.append(f'<rect x="40" y="99" width="320" height="52" fill="{G}" fill-opacity=".28"/>'); o.append(f'<rect x="40" y="115" width="320" height="20" fill="{R}" fill-opacity=".55"/>')
    return o+[line([(40+i*5.42,125-(y-m)*21) for i,y in enumerate(Y)],B,4.5)]
def pipes():
    o=[f'<rect x="{62+i*49}" y="{62}" width="38" height="78" rx="3" fill="{S}" fill-opacity=".8"/>' for i in range(6)]
    for i in range(6): x=81+i*49; c=(R,B,B,R,B,R)[i]; o+=[line([(x,140),(x,186 if c==R else 212)],c,5)]+[f'<rect x="{x-11+k*13}" y="{76+q*22}" width="9" height="12" fill="{c}" fill-opacity=".9"/>' for k in(0,1) for q in(0,1)]
    return o+[line([(38,186),(362,186)],R,9),line([(38,212),(362,212)],B,9)]
def road():
    import random; r=random.Random(8); o=[f'<path d="M112 238L236 10L292 10L168 238z" fill="{K}" fill-opacity=".55"/>',line([(140,238),(264,10)],W,3)]; f=lambda x,y:(x-140)*228+(y-238)*124
    for i in range(60):
        x,y=r.uniform(30,370),r.uniform(22,228); d=(228*(x-140)+124*(y-238))/259.5
        if abs(d)>34: o.append(dot(x,y,6.5,G if d>0 else B,.9))
    n=(228/259.5,124/259.5)
    for t,sg in((.22,-1),(.7,-1),(.48,1)): x,y=140+124*t,238-228*t; o+=[dot(x+sg*n[0]*25.5,y+sg*n[1]*25.5,10,W),dot(x+sg*n[0]*25.5,y+sg*n[1]*25.5,7,G if sg>0 else B)]
    return o
def shades():
    import random; r=random.Random(3); o=[f'<path d="M40 214L150 160L360 160L250 214z" fill="{S}" fill-opacity=".6"/>']
    for c,x,y,h in((B,120,196,70),(G,205,178,104),(R,275,190,52)):
        for _ in range(16): a,b,e=r.gauss(0,15),r.gauss(0,5),r.gauss(0,15); o+=[f'<ellipse cx="{x+a:.1f}" cy="{y+b:.1f}" rx="5" ry="2.2" fill="{c}" fill-opacity=".55"/>',line([(x+a,y+b),(x+a,y-h+e-10)],c,.7),dot(x+a,y-h+e-10,5.5,c)]
    return o
def drawer():
    import random; r=random.Random(4); o=[line([(200,18),(76,214),(324,214),(200,18)],S,3)]
    for _ in range(150):
        t=r.random()**.7; y=30+t*176; x=200+r.gauss(0,1)*t*50
        if abs(x-200)>t*112: continue
        o.append(dot(x,y,8-3.5*t,G,.95) if x>200-6+t*14 or t<.22 else f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7-2.5*t:.1f}" fill="none" stroke="{B}" stroke-width="1.6" stroke-opacity=".75"/>')
    return o+[line([(200,14),(200,222)],R,3.5)]
def pane():
    P=["...####...",".##...##..","......##..","....###...","......##..",".......##.",".##...##..","...####..."]; o=[]
    for i,l in enumerate(P):
        for j,c in enumerate(l): o.append(f'<rect x="{58+j*28.6:.1f}" y="{12+i*28}" width="26" height="25.5" rx="3" fill="{W if c=="#" else S}" fill-opacity="{.95 if c=="#" else .55}"/>')
    return o+[f'<rect x="{57+4*28.6:.1f}" y="{10+2*28}" width="87" height="85" rx="5" fill="{G}" fill-opacity=".34" stroke="{G}" stroke-width="5"/>']
def songs():
    o=[]; H=[(3,5,9,6,4,14,8,5,44,11),(4,46,6,9,5,8,12,7,10,16),(5,4,8,7,12,6,9,41,8,18)]
    for k,h in enumerate(H):
        y=78+k*72; o.append(line([(46,y),(354,y)],S,2)); m=max(h)
        o+=[f'<rect x="{52+j*30}" y="{y-v*1.35:.1f}" width="22" height="{v*1.35:.1f}" rx="3" fill="{R if v==m else B}" fill-opacity="{1 if v==m else .7}"/>' for j,v in enumerate(h)]
    return o
def towns():
    o=[]
    for k,(m,c) in enumerate(((.24,B),(.52,G))):
        y=112+k*104; D=[math.exp(-((i/40-m)/.17)**2/2) for i in range(41)]
        for i,v in enumerate(D): x=38+i*8; o.append(f'<rect x="{x}" y="{y-v*78:.1f}" width="6.4" height="{v*78:.1f}" rx="1.5" fill="{R if i>22 else c}" fill-opacity="{1 if i>22 else .75}"/>')
        o.append(line([(34,y),(368,y)],S,2.5))
    return o+[line([(220,8),(220,226)],W,4)]
def nextup():
    o=[]; T=[("t",1),("h",1),("e",1),("",1),("c",1),("a",1)]; f='font-family="ui-monospace,Menlo,monospace" font-weight="700"'
    for i,(c,_) in enumerate(T): o.append(f'<text x="{34+i*32}" y="134" font-size="48" {f} fill="{W}">{c}</text>')
    for k,(c,v,q) in enumerate((("t",1,R),("p",.55,B),("r",.36,B),("n",.2,B))): y=30+k*52; o+=[f'<rect x="272" y="{y}" width="{92*v:.0f}" height="30" rx="4" fill="{q}" fill-opacity="{1 if k==0 else .75}"/>',f'<text x="244" y="{y+25}" font-size="30" {f} fill="{q}">{c}</text>']
    return o
def manyways():
    import random; r=random.Random(6); o=[line([(40,150),(360,150)],S,2.5)]; V=sorted([r.gauss(48,7) for _ in range(15)]+[r.gauss(8,30) for _ in range(15)])
    for i,v in enumerate(V): x=48+i*10.5; c=G if v>28 else (R if v<0 else B); o+=[line([(x,150-v*1.45-15),(x,150-v*1.45+15)],c,2),dot(x,150-v*1.45,4.8,c)]
    return o
def slip():
    o=[f'<rect x="{70+(i%9)*22}" y="{34+(i//9)*22}" width="19" height="19" rx="2.5" fill="{S}" fill-opacity="{.35+.6*((i*37)%11)/11:.2f}"/>' for i in range(72)]
    return o+[f'<rect x="292" y="{34+i*22}" width="19" height="19" rx="2.5" fill="{G}" fill-opacity="{.45+.5*((i*5)%7)/7:.2f}"/>' for i in range(8)]+[f'<rect x="{70+i*22}" y="219" width="19" height="13" rx="2.5" fill="{R}" fill-opacity="{.45+.5*((i*5)%7)/7:.2f}"/>' for i in range(9)]
def spiral():
    import random; r=random.Random(2); o=[]
    for i in range(210):
        t=1+8.6*(i/209)**.6; a=(1-i/209)**3; x=200+t*math.cos(t)*17+r.gauss(0,1)*70*a; y=122+t*math.sin(t)*10.4+r.gauss(0,1)*50*a; o.append(dot(max(12,min(388,x)),max(10,min(230,y)),4.2,G if a<.02 else B,1-.55*a))
    return o
def lanes():
    o=[]
    for i in range(6): y=34+i*31; o+=[f'<rect x="40" y="{y}" width="{70 if i==0 else 66}" height="21" rx="3" fill="{R if i==0 else S}" fill-opacity="{1 if i==0 else .4}"/>',f'<rect x="114" y="{y}" width="{150+((i*53)%5)*3}" height="21" rx="3" fill="{B}"/>',f'<rect x="{270+((i*53)%5)*3}" y="{y}" width="{18+i*6}" height="21" rx="3" fill="{G}"/>']
    return o+[line([(346,22),(346,222)],W,3)]
def marks():
    import random; r=random.Random(9); o=[line([(150,18),(150,224)],S,2.5,),line([(40,140),(360,140)],S,2.5)]
    for _ in range(120):
        t=r.gauss(0,1); s=t+r.gauss(0,.75); x,y=200+t*62,122-s*42
        if 34<x<366 and 14<y<228: bad=(x>150)!=(y<140); o.append(dot(x,y,6 if bad else 4.4,R if bad else B,1 if bad else .7))
    return o
def library():
    import random; r=random.Random(4); o=[]
    for q in range(3):
        x=36; y=34+q*68; o.append(line([(28,y+56),(372,y+56)],S,3))
        while x<356:
            w=r.choice((11,14,17)); h=r.randint(38,54); hit=(q==1 and 196<x<212); o.append(f'<rect x="{x}" y="{y+56-h-(12 if hit else 0)}" width="{w-2}" height="{h}" rx="2" fill="{G if hit else B}" fill-opacity="{1 if hit else r.uniform(.28,.7):.2f}"/>'); x+=w
    return o
def unknown():
    o=[]; H=[1,2,2,3,4,5,7,9,12,16]; E=[1,1.4,1.5,1.7,1.8,1.8,1.8,1.6,1.2,.8]
    for i,(a,b) in enumerate(zip(H,E)): x=44+i*32; a*=9; b*=9; f=.25 if i<6 else 1; o+=[f'<rect x="{x}" y="{204-b:.1f}" width="26" height="{b:.1f}" rx="2" fill="{R}" fill-opacity="{f}"/>',f'<rect x="{x}" y="{202-b-a:.1f}" width="26" height="{a:.1f}" rx="2" fill="{B}" fill-opacity="{f}"/>']
    return o+[line([(233,24),(233,214)],G,3)]
def towers():
    import random; r=random.Random(3); o=[line([(28,214),(372,214)],S,2.5)]
    for i in range(20): h=34+r.uniform(-4,4); h=176 if i==13 else 88 if i==0 else h; o.append(f'<rect x="{32+i*17}" y="{214-h:.1f}" width="13" height="{h:.1f}" rx="3" fill="{R if i==13 else G if i==0 else B}"/>')
    return o+[line([(28,38),(372,38)],W,2)]
def tunnel():
    import random; r=random.Random(5); o=[line([(40,212),(360,52)],S,2)]
    for k in range(4): x=40+k*80; y=212-(k+1)*40-10; o.append(line([(x,y),(x+80,y)],G,3.5))
    for _ in range(110):
        t=r.uniform(0,320); late=r.random()<.13; d=r.expovariate(1/45) if late else r.uniform(1,7); y=212-t*.5-d; bad=y<212-(int(t//80)+1)*40-10
        if y>14: o.append(dot(40+t,y,5.2 if bad else 3.8,R if bad else B,1 if bad else .8))
    return o
def fields():
    import random; r=random.Random(8); o=[f'<rect x="30" y="30" width="180" height="180" fill="{S}" fill-opacity=".35"/>',f'<rect x="220" y="30" width="150" height="180" fill="{S}" fill-opacity=".35"/>']; M=[[0]*34 for _ in range(18)]
    for _ in range(38):
        w,h=r.randint(3,5),r.randint(2,4); x,y=r.randint(0,34-w),r.randint(0,18-h)
        for i in range(y,y+h):
            for j in range(x,x+w): M[i][j]=1
    for i in range(18):
        for j in range(18):
            if M[i][j]: o.append(f'<rect x="{30+j*10}" y="{30+i*10}" width="9.4" height="9.4" fill="#4fb286"/>')
    for a in range(6):
        for b in range(5): s=sum(M[a*3+i][18+b*3+j] for i in range(3) for j in range(3))/9; o.append(f'<rect x="{220+b*30}" y="{30+a*30}" width="28.5" height="28.5" fill="#4fb286" fill-opacity="{1 if s>.6 else .10+s*.5:.2f}"/>')
    return o
def rulers():
    o=[line([(34,52),(366,52)],S,2.5)]+[dot(x,52,6,W) for x in (44,62,70,92,108,140,214,352)]
    for k,(x,c) in enumerate(((196,B),(246,G),(222,R),(214,'#4fb286'))): y=92+k*34; o+=[line([(34,y+12),(366,y+12)],S,1.4),line([(x,y-4),(x,y+24)],c,6)]
    return o
def cellar():
    return [f'<rect x="{52+x*19}" y="{26+y*15.5:.1f}" width="16" height="12.5" rx="2" fill="{B if x in (3,9) else S}" fill-opacity="{1 if x in (3,9) else .42}"/>' for y in range(12) for x in range(16)]
def boxes():
    o=[f'<rect x="36" y="196" width="328" height="12" rx="4" fill="{S}"/>']
    for i,(x,y,c) in enumerate(((52,146,B),(134,146,B),(216,146,G),(298,146,B),(93,96,B),(175,96,R),(257,96,B),(134,46,G),(216,46,B))): o+=[f'<rect x="{x}" y="{y}" width="68" height="44" rx="4" fill="{c}"/>']+[line([(x+12+j*11,y+9),(x+12+j*11,y+35)],"#000000",1.6) for j in range(5)]
    return o
def fork():
    import random; r=random.Random(9); o=[]
    for _ in range(34):
        P=[(30,125)]; v=0
        for i in range(1,25): v+=r.gauss(0,8.4); P.append((30+i*8.6,max(16,min(224,125-v))))
        o.append(line(P,S,1.3))
    P=[(30,125)]; v=0
    for i in range(1,25): v+=4.1+r.gauss(0,3.2); P.append((30+i*8.6,125-v))
    q=[P[-1]]
    for i in range(1,17): q.append((P[-1][0]+i*8.2,P[-1][1]+i*1.9+r.gauss(0,5)))
    return o+[line([(236,16),(236,224)],W,1.6),line(P,"#4fb286",4.5),line(q,R,4.5)]
def table9():
    o=[f'<ellipse cx="200" cy="122" rx="118" ry="62" fill="{S}" fill-opacity=".45"/>']
    for i in range(9): a=-math.pi/2+i*2*math.pi/9; o.append(dot(200+158*math.cos(a),122+92*math.sin(a),16,G if i==0 else R if i==4 else B))
    return o
def redpen():
    o=[]
    for j in range(7):
        y=42+j*27; w=(300,250,318,276,304,232,190)[j]; o.append(line([(44,y),(44+w,y)],S if j in (1,3,6) else W,7 if j not in (1,3,6) else 5))
    return o+[line([(150,69),(300,69)],R,3),line([(94,123),(182,123)],R,3),f'<path d="M322 176 C352 160 366 196 336 206 C306 214 300 184 330 174" fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round"/>']
def rooms():
    o=[]
    for k in range(6):
        a=-math.pi/2+k*math.pi/3; x,y=200+128*math.cos(a),125+80*math.sin(a); P=[(x+24*math.cos(a+i*2*math.pi/5+math.pi),y+24*math.sin(a+i*2*math.pi/5+math.pi)) for i in range(5)]
        o+=[line([P[0],q],R if k==1 else S,1.6) for q in P[1:]]+[line([P[0],(200,125)],S,1.6)]+[dot(px,py,8 if i==0 else 5.5,G if i==0 else R if k==1 else B) for i,(px,py) in enumerate(P)]
    return o+[dot(200,125,10,W)]
def shift():
    o=[line([(302,22),(302,228)],G,2.5)]
    for j,(a,b,c) in enumerate(((36,84,B),(84,102,B),(102,132,B),(132,166,R),(174,216,'#4fb286'),(216,240,'#4fb286'),(240,264,'#4fb286'),(264,290,'#4fb286'))): o.append(f'<rect x="{a}" y="{30+j*25}" width="{b-a-3}" height="17" rx="4" fill="{c}"/>')
    return o+[f'<circle cx="348" cy="58" r="24" fill="{W}"/><circle cx="358" cy="50" r="21" fill="#0a0d13"/>']
def surge():
    o=[]
    for i in range(46):
        x=28+i*7.5; h=36 if i<9 else 36+min(1,(i-8)/7)*(132+16*math.sin(i*1.7)); o.append(f'<rect x="{x:.1f}" y="{214-h:.1f}" width="6" height="{h:.1f}" fill="{B if i<9 else R}"/>')
    return o+[line([(24,152),(376,152)],W,2.5)]
def scraps():
    import random; r=random.Random(4); o=[f'<rect x="{34+i*17}" y="24" width="14" height="22" rx="3" fill="{W}"/>' for i in range(20)]
    for j in range(8):
        s=r.randrange(0,8); n=r.randrange(9,13)
        if j%2==0: s=min(max(s,12-n),11)
        for i in range(n):
            if s+i<20: q=(s+i==11 and j%2==0) or r.random()<.03; o.append(f'<rect x="{34+(s+i)*17}" y="{62+j*20}" width="14" height="13" rx="2" fill="{G if q else B}" fill-opacity="{1 if q else .55}"/>')
    return o
def saw():
    o=[line([(28,196),(372,196)],'#4fb286',2.5)]; P=[(28,190)]; 
    for k in range(5): x=28+k*50; P+=[(x+46,190-34-k*9),(x+50,190)]
    P+=[(300,150),(330,96),(372,30)]
    return o+[line(P,B,4.5),line(P[-4:],R,4.5)]+[dot(78+k*50,214,5.5,G) for k in range(5)]
COVERS=dict(e10=saw,r12=redpen,c5=rooms,e4=shift,e9=surge,p3=scraps,c2=rulers,e3=cellar,e8=boxes,p4=fork,t6=table9,a8=library,a10=unknown,e5=towers,e6=tunnel,p5=fields,r11=manyways,a7=slip,a9=spiral,c10=lanes,p6=marks,r3=drawer,a3=pane,d11=songs,d12=towns,a6=nextup,m10=fishes,s12=rivers,r9=pipes,d6=road,d8=shades,s9=archer,r8=pairs,c4=board8,d10=percent,a1=eight,s6=lakehill,r6=tracks,c9=mutgrid,d9=climb,a2=cogs,s7=cups,r5=envelopes,c8=chain,d4=wavemap,m12=drawers,s5=fences,r4=bedside,d3=noise,c7=cutaxis,m11=corners,s4=funnel,r2=horse,d2=gaps,t5=coasts,e1=streets,s3=machines,m9=downhill,r1=doors,t2=digits1,d1=loaves,m8=zoom,s1=quartet,s2=seamap,c1=path,t1=flash,m1=cards,m2=angles,m3=pairing,m4=bridges,m5=moved,m7=svd,s10=walk,r10=did,c6=digits,d5=forest,a4=words,e7=people,p1=warm,t4=orbit)
