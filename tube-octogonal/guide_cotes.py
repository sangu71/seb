import math, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
W,t,Gl,Gp,Al,Ae=42.5,3.0,12.5,4.5,6.5,1.8
R=W/2/math.cos(math.pi/8); h=W/2
oct_=[(R*math.cos(math.pi/8+k*math.pi/4),R*math.sin(math.pi/8+k*math.pi/4)) for k in range(8)]
s=W*math.tan(math.pi/8)/2   # demi-plat
def outer():
    P=[]
    for k in range(8):
        a=oct_[k]; P.append(a)
        if k==1: P+= [(Gl/2,h),(Gl/2,h-Gp),(-Gl/2,h-Gp),(-Gl/2,h)]
        if k==5: P+= [(-Gl/2,-h),(-Gl/2,-h+Gp),(Gl/2,-h+Gp),(Gl/2,-h)]
    return P
C={'T':'#d62728','B':'#1f77b4','G':'#2ca02c','V':'#9467bd'}
def dim(ax,p,q,lab,col,off=(0,0),fs=12,at=None):
    ax.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='<|-|>',color=col,lw=2,shrinkA=0,shrinkB=0,mutation_scale=14))
    m=at if at else ((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1])
    if lab: ax.text(*m,lab,color='white',fontsize=fs,fontweight='bold',ha='center',va='center',bbox=dict(boxstyle='round,pad=0.25',fc=col,ec='none'))
fig=plt.figure(figsize=(21,11.5))
ax=fig.add_axes([0.02,0.06,0.47,0.86])
P=np.array(outer()+[outer()[0]]); ax.fill(P[:,0],P[:,1],color='#bbb'); 
# intérieur approx : contour décalé
import manifold3d as m3
cs=m3.CrossSection([outer()]); inn=cs.offset(-t,m3.JoinType.Miter).to_polygons()[0]; I=np.vstack([inn,inn[:1]])
ax.fill(I[:,0],I[:,1],color='white')
for x0,y0,w,hh in [(h-t-Al,-Ae/2,Al,Ae),(-h+t,-Ae/2,Al,Ae),(-Ae/2,h-Gp-t-Al,Ae,Al),(-Ae/2,-h+Gp+t,Ae,Al)]:
    ax.add_patch(plt.Rectangle((x0,y0),w,hh,color='#bbb'))
ax.plot(P[:,0],P[:,1],'k-',lw=1.2); ax.plot(I[:,0],I[:,1],'k-',lw=1.2)
# cotes
for xx in(-h,h): ax.plot([xx,xx],[-8,-26],color='#d62728',lw=1,ls='--')
dim(ax,(-h,-25),(h,-25),'T1','#d62728',at=(0,-25))
dim(ax,(-26,-h),(-26,h),'T2','#d62728')
dim(ax,(3.5,-h+Gp),(3.5,h-Gp),'T3','#1f77b4',at=(3.5,-9.5))
dim(ax,(-Gl/2,h+2.2),(Gl/2,h+2.2),'T4','#2ca02c')
d=W/2; u=np.array([math.cos(math.pi/4),math.sin(math.pi/4)])
dim(ax,tuple(-d*u+[-2.5,2.5]),tuple(d*u+[-2.5,2.5]),'T5','#d62728',at=(-11.5,-6.5))
dim(ax,(-h,6),(-h+t,6),'T6','#9467bd',at=(-h-3.4,6),fs=10)
dim(ax,(-4.2,h-Gp),(-4.2,h-Gp-t),'T7','#9467bd',at=(-7.2,h-Gp-t/2),fs=10)
dim(ax,(-h+t+Al,3.2),(h-t-Al,3.2),'T8','#1f77b4',at=(8.5,3.2))
dim(ax,(-3.5,h-Gp-t-Al),(-3.5,-h+Gp+t+Al),'T9','#1f77b4',at=(-3.5,-3.5))
ax.annotate('T10 épaisseur\nd’une ailette',xy=(h-t-Al/2,-Ae/2),xytext=(h-t-Al/2,-8),color='#9467bd',ha='center',fontsize=10,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color='#9467bd',lw=2))
dim(ax,(h+2.2,-s),(h+2.2,s),'T11','#2ca02c',at=(h+5,0))
dim(ax,(Gl/2,h+2.2),(s,h+2.2),'T12','#2ca02c',at=(s+1,h+5),fs=10)
ax.set_aspect('equal'); ax.set_xlim(-31,31); ax.set_ylim(-28,31); ax.axis('off')
ax.set_title('Profil du tube, vu de dessus (schéma, pas à l\'échelle exacte)',fontsize=14)
# photo
ax2=fig.add_axes([0.50,0.30,0.30,0.62]); im=Image.open('/tmp/claude-0/s/337867330490/scratchpad/t/t7.jpg').crop((1260,1560,2680,2980)); ax2.imshow(im)
k=1/0.634; Q=lambda x,y:(x*k,y*k)
def pdim(p,q,lab,col,at):
    ax2.annotate('',xy=Q(*q),xytext=Q(*p),arrowprops=dict(arrowstyle='<|-|>',color=col,lw=2.2,mutation_scale=14))
    m=Q(*at); ax2.text(*m,lab,color='white',fontsize=10,fontweight='bold',ha='center',va='center',bbox=dict(boxstyle='round,pad=0.2',fc=col,ec='none'))
pdim((38,520),(858,560),'T1','#d62728',(700,552)); pdim((300,10),(560,10),'T4','#2ca02c',(430,10))
pdim((95,442),(690,402),'T8','#1f77b4',(610,408)); pdim((470,275),(470,600),'T9','#1f77b4',(470,330))
pdim((290,45),(300,840),'T2','#d62728',(296,790)); pdim((520,100),(530,735),'T3','#1f77b4',(527,670))
ax2.axis('off'); ax2.set_title('Les mêmes codes sur ta photo (repérage)',fontsize=12)
txt=("COMMENT MESURER (pied à coulisse, en mm, 1 décimale)\n\n"
"EXTÉRIEUR — becs extérieurs\n"
"T1  entre les 2 plats gauche/droite (sans gorge)\n"
"T2  hauteur totale, sur les lèvres haut/bas\n"
"T3  entre les 2 fonds de gorge (becs fins, ou\n      T2 moins 2 × profondeur avec la jauge)\n"
"T5  entre 2 plats diagonaux opposés\n"
"T11 longueur d'un plat droit (règle/becs)\n"
"T4  ouverture de la gorge (becs intérieurs)\n"
"T12 largeur d'une lèvre (du coin au bord de gorge)\n\n"
"INTÉRIEUR — becs intérieurs\n"
"T8  pointe ailette gauche → pointe ailette droite\n"
"T9  pointe ailette haut → pointe ailette bas\n\n"
"ÉPAISSEURS — becs extérieurs, bien à plat\n"
"T6  paroi d'un plat droit\n"
"T7  paroi au fond d'une gorge\n"
"T10 épaisseur d'une ailette (à mi-longueur)\n\n"
"SYMÉTRIE (2 contrôles suffisent)\n"
"S1  T4 de la gorge du bas = celle du haut ?\n"
"S2  T5 sur l'autre paire de diagonales = ?\n\n"
"Mesure loin des bords abîmés, à mi-hauteur\nsi possible. Évite les bavures bleues.")
fig.text(0.805,0.92,txt,va='top',fontsize=10.2,family='DejaVu Sans',linespacing=1.35)
fig.text(0.50,0.24,"Réponds simplement :  T1 = …  T2 = …  T3 = …  T4 = …  T5 = …  T6 = …\n"
                   "T7 = …  T8 = …  T9 = …  T10 = …  T11 = …  T12 = …  S1 = …  S2 = …",fontsize=13,family='monospace')
fig.suptitle('Tube octogonal — cotes à relever',fontsize=18,fontweight='bold')
plt.savefig('guide-cotes-tube.png',dpi=110)
