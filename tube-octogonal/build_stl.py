# Même géométrie que tube-octogonal.scad, sans OpenSCAD (manifold3d + trimesh)
import manifold3d as m3, trimesh, numpy as np, math
CS=m3.CrossSection
H,T1,T3,T4,T6,T7,T8,T9,T10,T11,T12=100,37,30,8.5,2.5,1.5,20.5,13.5,1.57,16,3.4
h=T1/2; Gp=(T1-T3)/2; R=h/math.cos(math.pi/8)
Lh=T4+2*T12
oct_=CS([[(Lh/2,h),(-Lh/2,h),(-h,T11/2),(-h,-T11/2),(-Lh/2,-h),(Lh/2,-h),(h,-T11/2),(h,T11/2)]])
# T5 (entre plats en biais) recalculé
import numpy as np
d=np.array([h-Lh/2,T11/2-h]);n=np.array([-d[1],d[0]])/np.hypot(*d);print('T5 calculé = %.2f'%(2*abs(np.dot(n,[Lh/2,h]))))
def sq(x,y,w,hh): return CS.square([w,hh]).translate([x,y])
cont=oct_-sq(-T4/2,h-Gp,T4,Gp+1)-sq(-T4/2,-h-1,T4,Gp+1)
trou=cont.offset(-T6,m3.JoinType.Miter)+sq(-(T4/2+T6),h-Gp-T6-0.01,T4+2*T6,T6-T7+0.01)+sq(-(T4/2+T6),-h+Gp+T7,T4+2*T6,T6-T7+0.01)
prof=cont-trou
Ch,Cr,Cn=2,0.6,10
AILETTES=False
for s in((-1,1) if AILETTES else ()):
    prof+=sq(T8/2 if s>0 else -h+T6-0.01,-T10/2,h-T6-T8/2+0.01,T10)
    prof+=sq(-T10/2,T9/2 if s>0 else -h+Gp+T7-0.01,T10,h-Gp-T7-T9/2+0.01)
M=m3.Manifold.extrude(prof,H-Ch).translate([0,0,Ch])
for i in range(Cn):
    p=cont.offset(-Cr*(1-(i+0.5)/Cn),m3.JoinType.Miter)-trou
    M+=m3.Manifold.extrude(p,Ch/Cn+0.01).translate([0,0,i*Ch/Cn])
m=M.to_mesh()
T=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts); T.apply_translation(-T.bounds[0]); T.export('tube-octogonal.stl')
print('watertight',T.is_watertight,'dims',np.round(T.extents,2),'vol %.1f cm3'%(T.volume/1000))
