# Génère les STL avec la même géométrie que pieces-z489.scad (OpenSCAD absent ici).
# Repère du corps : X longueur, Y hauteur (0 = bord des crans), Z épaisseur (dos z=0, face avant z=B3).
import manifold3d as m3, trimesh, numpy as np
M=m3.Manifold; S=64
def box(x,y,z,dx,dy,dz): return M.cube([dx,dy,dz]).translate([x,y,z])
def cyl(x,y,z,d,h): return M.cylinder(h,d/2,d/2,S).translate([x,y,z])
A1=A2=23.5;A3=8.3;A4=13.1;A5=7.6;A6=2.8;r=A3/2
pl=box(0,0,0,A1,A2,A6)-box(A1-A4+r,A2-A5-A3,-1,A4,A3,A6+2)-cyl(A1-A4+r,A2-A5-r,-1,A3,A6+2)
B1,B2,B3,B4,B5,B6,B17=40.1,21.3,6.7,37.6,11.6,5.0,1.7
B7,B7p,B8,B9,B10,B11,B12,B13,B14,B15,B16=3.5,1.5,9.0,20.7,5.3,2.8,2.3,1.5,6.1,3.5,9.8
C1,C2,C3,C4,C5,C6=5.0,3.0,8.7,6.8,4.4,3.6
# corps + bande à crans en saillie à l'avant (hauteur C5, saillie C6) + relief au dos côté crans
c=box(0,0,0,B1,B2,B3)+box(0,0,B3-0.01,B1,C5,C6+0.01)+box(B16,B15,-B11,B9,B10,B11+0.01)
c-=box((B1-B4)/2,B2-B17-B5,B3-B6,B4,B5,B6+1)                 # logement avant
c-=box(-1,B2-B14-B12,-1,B1+2,B12,B13+1)                       # rainure au dos, côté opposé aux crans
Rf=1.0                                                        # rainure avant 1 x 1 mm, juste au-dessus de la bande à crans
c-=box(-1,C5,B3-Rf,B1+2,Rf,Rf+1)
for i in range(4):                                            # crans en U ouverts vers le haut, à travers la bande
    x=C4+i*C3; yb=C5-C2+C1/2
    c-=box(x-C1/2,yb,B3,C1,C2,C6+1); c-=cyl(x,yb,B3,C1,C6+1)
for s in(-1,1):                                               # HYPOTHÈSE : creux ronds sur la tranche opposée aux crans
    c-=M.cylinder(B7p+1,B7/2,B7/2,S).rotate([-90,0,0]).translate([B1/2+s*B8/2,B2-B7p,B3/2])
ROT=trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])  # bord des crans (y=0) posé sur le plateau
def save(man,fn,rot=None):
    mg=man.to_mesh(); t=trimesh.Trimesh(mg.vert_properties[:,:3],mg.tri_verts)
    if rot is not None: t.apply_transform(rot)
    t.apply_translation(-t.bounds[0]); t.export(fn)
    print(fn,'watertight',t.is_watertight,'corps',len(t.split(only_watertight=False)),'vol %.0f mm3'%t.volume,'dims',np.round(t.extents,2))
    return t
save(pl,'plaquette-z489.stl')
save(c,'corps-z489.stl',ROT)
# ---- Pièce assemblée : plaquette debout sur le relief, centrée en longueur, face alignée sur le bord
#      du relief côté rainure, enfoncée de 1,5 mm, fente vers l'extérieur ----
xc=B16+B9/2; y0=B15+B10-A6; zb=-B11+1.5
T=np.array([[0,1,0,xc-A2/2],[0,0,1,y0],[-1,0,0,zb],[0,0,0,1]],float)
pl_m=pl.to_mesh(); pt=trimesh.Trimesh(pl_m.vert_properties[:,:3],pl_m.tri_verts); pt.apply_transform(T)
pm=m3.Manifold(m3.Mesh(vert_properties=np.asarray(pt.vertices,np.float32),tri_verts=np.asarray(pt.faces,np.uint32)))
save(c+pm,'piece-z489.stl',ROT)
