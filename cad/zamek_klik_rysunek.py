# podgląd: pierścienie z przegrodami + przekrój języczka przed i po
import sys, os; TU=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,TU); import zamek as Z
from PIL import Image, ImageDraw, ImageFont
F=lambda s,b=0: ImageFont.truetype('arialbd.ttf' if b else 'arial.ttf',s)
W,H=2000,1240; im=Image.new('RGB',(W,H),(246,243,236)); d=ImageDraw.Draw(im)
S=6.0; CX,CY=560,660
def P(x,y): return (CX+x*S, CY-y*S)
def poly(sh,c):
    for g in getattr(sh,'geoms',[sh]):
        if g.geom_type!='Polygon': continue
        d.polygon([P(*q) for q in g.exterior.coords],fill=c)
        for h in g.interiors: d.polygon([P(*q) for q in h.coords],fill=KOL)
from shapely import affinity
kol=['#cfab5c','#c39c48','#b48b3a']
poly(Z.circle(84),'#d8d6cf')
for k in range(3):
    KOL=kol[k]; r=Z.SLOT[k][(Z.SOL[k]+[5,3,7][k])%Z.N[k]]
    poly(Z.circle(Z.B[k]-.15),'#4b3d1e'); KOL='#4b3d1e'; poly(Z.ring(Z.B[k+1]+.15,Z.B[k]-.15),kol[k])
    KOL=kol[k]
    band=Z.ring(Z.B[k+1]+.15,Z.B[k]-.15)
    poly(affinity.rotate(Z.przegrody(k).intersection(band),r,origin=(0,0)),'#6e5520')
    poly(affinity.rotate(Z.glyph_shape(k),r,origin=(0,0)),'#282624')
poly(Z.circle(Z.B[3]-.15),'#282624')
d.polygon([P(0,80.9),P(-2.3,84.9),P(2.3,84.9)],fill='#a32d2d')
d.text((60,40),'Zamek: przegrody między glifami i mocniejszy klik',font=F(44,1),fill='#222')
d.text((60,100),'Przegroda: rowek 1 × 0,4 mm, 2 mm od krawędzi pierścienia. Glif jest na miejscu, gdy stoi między dwoma rowkami pod znacznikiem.',font=F(24),fill='#444')
# przekrój wzdłuż języczka
def przekroj(y0,t,h,r0,r1,dol,rd,tyt,op):
    s=26; x0=1220; X=lambda x:x0+(x+18)*s; Y=lambda z:y0-(z-2)*s
    d.text((x0-10,y0-300),tyt,font=F(32,1),fill='#222')
    R=lambda a,b,c,e,f: d.rectangle([X(a),Y(e),X(c),Y(b)],fill=f)
    R(-20,7.6-2.6,7,8.2,'#cfab5c')                                # pierścień
    d.polygon([(X(-rd[0]),Y(5)),(X(rd[0]),Y(5)),(X(rd[1]),Y(5+dol)),(X(-rd[1]),Y(5+dol))],fill='#f6f3ec')
    R(-20,2,-18,5,'#b9b6ad'); R(4,2,7,5,'#b9b6ad'); R(-18,5-t,3,5,'#b9b6ad')
    d.polygon([(X(-r0),Y(5)+1),(X(r0),Y(5)+1),(X(r1),Y(5+h)),(X(-r1),Y(5+h))],fill='#a32d2d')
    d.text((x0-10,y0+16),op,font=F(24),fill='#444')
przekroj(500,1.6,.7,1.1,.7,.8,(1.2,1.2),'Dotąd: 1 języczek na pierścień','wypustka 0,7 mm, język 1,6 mm')
przekroj(930,Z.JEZ_T,Z.WYP_H,Z.WYP_R0,Z.WYP_R1,Z.DOL_H,(Z.WYP_R0+.15,Z.WYP_R1+.15),'Teraz: 3 języczki na pierścień, co ok. 120°','wypustka 1,1 mm (stożek), język 1,2 mm\nz wyliczeń klik ok. 2–2,5 × mocniejszy')
d.text((1210,1040),'żółte: pierścień (spód z dołkiem)   szare: korpus z języczkiem   czerwone: wypustka',font=F(19),fill='#666')
d.text((1210,1090),'Najpierw wydrukuj test: testy/zamek_klik + pierścień 5 + środek 6.',font=F(24,1),fill='#222')
im.save(os.path.join(TU,'podglad','zamek_klik.png'))
