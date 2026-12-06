import math, itertools, sys
def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def lin(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def delin(c): c=max(0,min(1,c)); return 12.92*c if c<=0.0031308 else 1.055*c**(1/2.4)-0.055
def L(h): r,g,b=[lin(x) for x in hx(h)]; return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b): la,lb=sorted((L(a),L(b)),reverse=True); return (la+0.05)/(lb+0.05)
def lab_lin(rgb):
    r,g,b=rgb; X=(0.4124*r+0.3576*g+0.1805*b)/0.95047; Y=(0.2126*r+0.7152*g+0.0722*b); Z=(0.0193*r+0.1192*g+0.9505*b)/1.08883
    f=lambda t: t**(1/3) if t>0.008856 else 7.787*t+16/116
    return (116*f(Y)-16, 500*(f(X)-f(Y)), 200*(f(Y)-f(Z)))
def lab(h): return lab_lin([lin(x) for x in hx(h)])
def de(a,b): return math.dist(a,b)
M={"deutan":[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
   "protan":[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
   "tritan":[[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]}
def sim(h,k):
    c=[lin(x) for x in hx(h)]; m=M[k]; return lab_lin([max(0,min(1,sum(m[i][j]*c[j] for j in range(3)))) for i in range(3)])
def mix(h,t,to="#FFFFFF"):
    a,b=hx(h),hx(to); return '#'+''.join(f'{round((x+(y-x)*t)*255):02X}' for x,y in zip(a,b))
def textsafe(h, ground="#123840", target=4.5):
    t=0
    while cr(mix(h,t),ground)<target and t<1: t+=0.02
    return mix(h,t)
def report(pal, others={}):
    rows=[]
    for (a,x),(b,y) in itertools.combinations(list(pal.items())+list(others.items()),2):
        if a in others and b in others: continue
        rows.append((de(lab(x),lab(y)), min(de(sim(x,k),sim(y,k)) for k in M), a, b))
    print("closest normal:", [(round(d),a,b) for d,_,a,b in sorted(rows)[:8]])
    print("closest CVD:   ", [(round(c),a,b) for _,c,a,b in sorted(rows,key=lambda r:r[1])[:8]])
