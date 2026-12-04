# Génère les STL avec la même géométrie que pieces-z489.scad (OpenSCAD absent ici).
import manifold3d as m3, trimesh, numpy as np
M=m3.Manifold; S=64
def box(x,y,z,dx,dy,dz): return M.cube([dx,dy,dz]).translate([x,y,z])
def cyl(x,y,z,d,h): return M.cylinder(h,d/2,d/2,S).translate([x,y,z])
A1=A2=23.5;A3=8.3;A4=13.1;A5=7.6;A6=2.8;r=A3/2
pl=box(0,0,0,A1,A2,A6)-box(A1-A4+r,A2-A5-A3,-1,A4,A3,A6+2)-cyl(A1-A4+r,A2-A5-r,-1,A3,A6+2)
B1,B2,B3,B4,B5,B6,B17=40.1,21.3,6.7,37.6,11.6,5.0,1.7
B7,B7p,B8,B9,B10,B11,B12,B13,B14,B15,B16=3.5,1.5,9.0,20.7,5.3,2.8,2.3,1.5,6.1,3.5,9.8
C1,C2,C3,C4,C6=5.0,3.0,8.7,6.8,3.6
c=box(0,0,0,B1,B2,B3)+box(B16,B2-B15-B10,-B11,B9,B10,B11+0.01)
c-=box((B1-B4)/2,B2-B17-B5,B3-B6,B4,B5,B6+1)
c-=box(-1,B14,-1,B1+2,B12,B13+1)
for i in range(4):
    x=C4+i*C3; c-=box(x-C1/2,-1,B3-C6,C1,C2-C1/2+1,C6+1); c-=cyl(x,C2-C1/2,B3-C6,C1,C6+1)
for s in(-1,1):
    c-=M.cylinder(B7p+1,B7/2,B7/2,S).rotate([-90,0,0]).translate([B1/2+s*B8/2,B2-B7p,B3/2])
def save(man,fn,flip=False):
    mg=man.to_mesh(); t=trimesh.Trimesh(mg.vert_properties[:,:3],mg.tri_verts)
    if flip: t.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))
    t.apply_translation(-t.bounds[0]); t.export(fn)
    print(fn,'watertight',t.is_watertight,'vol %.0f mm3'%t.volume,'dims',np.round(t.extents,2))
save(pl,'plaquette-z489.stl')
save(c,'corps-z489.stl',flip=True)   # face avant posée sur le plateau

# ---- Pièce assemblée : plaquette debout sur le relief du dos ----
# Repère du corps : X longueur, Y hauteur, Z épaisseur (dos z=0, relief vers z<0).
# Côté fermé de la plaquette au fond de la rainure (z=B13), fente vers l'extérieur ; centrée en longueur et sur la rainure.
# Placée sur le relief du dos, centrée en longueur, contre le bord côté rainure (demande de Flo), enfoncée de 1,5 mm
xc=B16+B9/2; yc=B2-B15-B10+A6/2; zb=-B11+1.5   # face alignée sur le bord du relief côté rainure
T=np.array([[0,1,0,xc-A2/2],[0,0,1,yc-A6/2],[-1,0,0,zb],[0,0,0,1]],float)
pl_m=pl.to_mesh(); pt=trimesh.Trimesh(pl_m.vert_properties[:,:3],pl_m.tri_verts); pt.apply_transform(T)
pm=m3.Manifold(m3.Mesh(vert_properties=np.asarray(pt.vertices,np.float32),tri_verts=np.asarray(pt.faces,np.uint32)))
save(c+pm,'piece-z489.stl',flip=True)   # face avant sur le plateau, plaquette debout
