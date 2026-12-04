# Même géométrie que tube-octogonal.scad, sans OpenSCAD (manifold3d + trimesh)
import manifold3d as m3, trimesh, numpy as np, math
CS=m3.CrossSection
H,W,t,Gl,Gp,Al,Ae=100,37,2.61,10.88,3.92,5.66,1.57
R=W/2/math.cos(math.pi/8)
oct_=CS([[(R*math.cos(math.pi/8+k*math.pi/4),R*math.sin(math.pi/8+k*math.pi/4)) for k in range(8)]])
def sq(x,y,w,h): return CS.square([w,h]).translate([x,y])
cont=oct_-sq(-Gl/2,W/2-Gp,Gl,Gp+1)-sq(-Gl/2,-W/2-1,Gl,Gp+1)
prof=cont-cont.offset(-t,m3.JoinType.Miter)
for s in(-1,1):
    prof+=sq(W/2-t-Al if s>0 else -W/2+t-0.01,-Ae/2,Al+0.01,Ae)
    prof+=sq(-Ae/2,W/2-Gp-t-Al if s>0 else -W/2+Gp+t-0.01,Ae,Al+0.01)
m=m3.Manifold.extrude(prof,H).to_mesh()
T=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts); T.apply_translation(-T.bounds[0]); T.export('tube-octogonal.stl')
print('watertight',T.is_watertight,'dims',np.round(T.extents,2),'vol %.1f cm3'%(T.volume/1000))
