# One coupon: A) fins on a block face, B) plain counterbore facing down, C) same with the R3.5 stepped bridges,
# D) sacrificial layer, E) free-standing walls. Layers 0.2, first layer 0.25 (U1 Standard).
import FreeCAD as App, Part, Mesh, MeshPart, os
V=App.Vector
here=os.environ['OUT']
def box(x,y,z,dx,dy,dz): return Part.makeBox(dx,dy,dz,V(x,y,z))
def cyl(x,y,z,r,h): return Part.makeCylinder(r,h,V(x,y,z))
W=[0.2,0.3,0.35,0.4,0.45,0.5,0.6,0.85]
base=box(0,0,0,100,60,1.05)
parts=[base]
parts.append(box(5,40,0,80,15,6.05))           # fin host block, face at y=40
for i,w in enumerate(W):
    parts.append(box(10+i*9-w/2,38.5,0,w,1.6,6.05))      # fins 1.5 mm proud
    parts.append(box(10+i*9-w/2,20,0,w,12,6.05))         # free walls 12 long
s=parts[0]
for p in parts[1:]: s=s.fuse(p)
s=s.removeSplitter()
# counterbore blocks as separate island: z top 10.05
def block(x,kind):
    b=box(x,-30,0,16,16,10.05); cx,cy=x+8,-22
    R,r,zt=4.5,2.25,4.05     # 9 mm bore, 4.5 mm hole, ledge at 4.05 (layer plane 0.25+19*0.2)
    b=b.cut(cyl(cx,cy,-1,R,zt+1))
    if kind=='plain': return b.cut(cyl(cx,cy,-1,r,20))
    if kind=='step':
        slot=box(cx-10,cy-r,zt-.0,20,2*r,0.2).common(cyl(cx,cy,zt,R,0.2))
        sq=box(cx-r,cy-r,zt+.2,2*r,2*r,0.2)
        return b.cut(slot).cut(sq).cut(cyl(cx,cy,zt+.4,r,20))
    if kind=='sac': return b.cut(cyl(cx,cy,zt+.2,r,20))
allp=[s]+[block(5+i*25,k) for i,k in enumerate(['plain','step','sac'])]
comp=Part.makeCompound(allp)
m=MeshPart.meshFromShape(Shape=comp,LinearDeflection=0.01,AngularDeflection=0.1)
m.write(os.path.join(here,'coupon.stl'))
print([p.isValid() for p in allp], comp.BoundBox)
