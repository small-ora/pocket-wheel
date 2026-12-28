"""CadQuery 2.7. A single solid for an ergonomic print. Millimetres.
Coordinates for the sketches are measured from the top left of the face.
The bottom of the part in the printer is the player's back.
"""
from pathlib import Path
import cadquery as cq
from math import sin,cos,radians
dest = Path(__file__).resolve().parent
W,H,T,R = 65,112,15,7
X,Y = 32.5,80.5
body=(cq.Workplane("XY").box(W,H,T,centered=(False,False,False))
      .edges("|Z").fillet(R).edges(">Z").fillet(1.6).edges("<Z").chamfer(.8))
def xy(x,y,z):
    return cq.Workplane("XY", origin=(x,H-y,z))
def pill(x,y,z,w,h,d,r):
    return xy(x,y,z).box(w,h,d,centered=(True,True,False)).edges("|Z").fillet(r)
def disk(r,z,h):return xy(X,Y,z).circle(r).extrude(h)
def mark(x,y,w,h):
    return xy(x,y,T-.78).box(w,h,1,centered=(True,True,False))
def polygon(pts):
    return xy(0,0,T-.78).polyline([(x,-y) for x,y in pts]).close().extrude(1)
# Display recess and annular seams. Keep every surface connected to the print.
body=body.cut(pill(X,31.86,T-.65,49.96,37.72,1.7,1.2))
body=body.cut(disk(23,T-.87,2)).union(disk(22.35,T-1,.68)).union(disk(8,T-1,1))
body=body.cut(xy(X,Y,T-.97).circle(8.65).circle(8).extrude(1.4))
# Up: back chevron. Left/right: previous/next. Bottom: play/pause.
body=body.cut(polygon([(X+1.6,Y-17.6),(X-.5,Y-16),(X+1.6,Y-14.4),
                       (X+.95,Y-13.65),(X-2.1,Y-16),(X+.95,Y-18.35)]))
for side in (-1,1):
    x=X+16*side
    body=body.cut(mark(x+1.95*side,Y,.72,3.7))
    body=body.cut(polygon([(x-1.65*side,Y-1.85),(x+1.02*side,Y),(x-1.65*side,Y+1.85)]))
body=body.cut(polygon([(X-2.8,Y+14.25),(X-.05,Y+16),(X-2.8,Y+17.75)]))
for x in (.9,2.38):body=body.cut(mark(X+x,Y+16,.77,3.5))
# Blind, shallow connector reliefs. There are no usable sockets or internals.
body=body.cut(cq.Workplane("XZ",origin=(12.5,1.45,7.5)).circle(3.15).extrude(2))
body=body.cut(cq.Workplane("XZ",origin=(X,1.45,7.5)).box(10.2,4.2,2,centered=(True,True,False)).edges("|Y").fillet(1.9))
body=body.cut(cq.Workplane("YZ", origin=(-.1,H-60,7.5)).box(10,2.5,.75,centered=(True,True,False)).edges("|X").fillet(1))
solid=body.val()
assert solid.isValid() and len(body.solids().vals())==1
bb=solid.BoundingBox()
assert all(abs(a-b)<.01 for a,b in zip((bb.xlen,bb.ylen,bb.zlen),(W,H,T)))
print('One solid, mm',bb.xlen,bb.ylen,bb.zlen,'cm3',round(solid.Volume()/1000,2))
cq.exporters.export(body,str(dest/'grip-P0.step'))
cq.exporters.export(body,str(dest/'grip-P0.stl'),tolerance=.02,angularTolerance=.08)
