"""P1 ergonomic dummy, split shells, board gauge and clearance tests.
Run with CadQuery 2.7, numpy and kicad-cli 10. All coordinates in mm.
See mechanical/README.md. Outputs are kept under build/, never over a PCB.
"""
from itertools import combinations
from pathlib import Path
from subprocess import run
import math
import cadquery as cq
import p1 as d

root = Path(__file__).resolve().parents[1]
out = root/'build'
out.mkdir(exist_ok=True)
W,H,T,X,Y = d.W,d.H,d.T,d.X,d.Y
low,high = d.PCB[4:]
def xy(x,y,z):
    return cq.Workplane('XY',origin=(x,H-y,z))

def block(x,y,w,h,b,t,r=0.):
    o=xy(x+w/2,y+h/2,b).box(w,h,t-b,centered=(True,True,False))
    return o.edges('|Z').fillet(r) if r else o

def cyl(x,y,r,b,t):
    return xy(x,y,b).circle(r).extrude(t-b)

def shell_blank(s):
    return (block(s,s,W-2*s,H-2*s,s,T-s,d.PLAN-s)
            .edges('<Z').fillet(d.BACK-s).edges('>Z').fillet(d.FRONT-s))

def round_end(x,z,w,h,r,y,depth):
    return (cq.Workplane('XZ',origin=(x,H-y,z))
            .box(w,h,depth,centered=(True,True,False)).edges('|Y').fillet(r))

def jack(r,y,depth):
    return cq.Workplane('XZ',origin=(d.JACK_X,H-y,d.JACK_Z)).circle(r).extrude(depth)

def ports(item, depth):
    y=H-depth
    return (item.cut(jack(d.JACK_DIA/2,y,depth+1))
            .cut(round_end(d.USB_X,d.USB_Z,d.USB_W,d.USB_H,2.,y,depth+1))
            .cut(cq.Workplane('YZ',origin=(-1,H-d.SIDE_Y,d.SIDE_Z))
                 .box(10.,2.8,depth+1,centered=(True,True,False)).edges('|X').fillet(1.25)))

def symbol_cuts():
    def stroke(x,y,w,h):
        return block(x-w/2,y-h/2,w,h,T-.78,T+.5)
    def poly(ps):
        return xy(0,0,T-.78).polyline([(x,-y) for x,y in ps]).close().extrude(1.3)
    yield poly([(X+1.6,Y-17.6),(X-.5,Y-16),(X+1.6,Y-14.4),
                (X+.95,Y-13.65),(X-2.1,Y-16),(X+.95,Y-18.35)])
    for s in (-1,1):
        x=X+16*s
        yield stroke(x+1.95*s,Y,.72,3.7)
        yield poly([(x-1.65*s,Y-1.85),(x+1.02*s,Y),(x-1.65*s,Y+1.85)])
    yield poly([(X-2.8,Y+14.25),(X-.05,Y+16),(X-2.8,Y+17.75)])
    for x in (.9,2.38):
        yield stroke(X+x,Y+16,.77,3.5)

outer=shell_blank(0)
# A printable, single-piece hand-feel model. Connector marks are blind.
glass=d.GLASS
grip=ports(outer,2.0).cut(block(*glass,T-.35,T+.5,1.8))
grip=grip.cut(block(*d.WINDOW,T-.65,T+.5,.8))
grip=(grip.cut(cyl(X,Y,23.3,T-.92,T+.5)).union(cyl(X,Y,22.65,T-1.,T-.32))
      .cut(cyl(X,Y,8.65,T-.97,T+.5)).union(cyl(X,Y,8.,T-1.,T)))
cuts=list(symbol_cuts())
for s in cuts:
    grip=grip.cut(s)

# Offset radii give a constant normal wall thickness even around the rolls.
shell=outer.cut(shell_blank(d.WALL))
rear=shell.intersect(block(-1,-1,W+2,H+2,-1,d.SPLIT)).faces('>Z').edges().chamfer(.15)
front=shell.intersect(block(-1,-1,W+2,H+2,d.SPLIT,T+1)).faces('<Z').edges().chamfer(.15)
rear=ports(rear,5.)
front=front.cut(block(*d.WINDOW,12.,T+1,.8)).cut(cyl(X,Y,23.3,12.,T+1))
for x,y in d.HOLES:
    # M2 trial mounting. No threaded inserts. Rear screws sandwich the board.
    rear=(rear.union(cyl(x,y,d.POST/2,.7,low))
          .cut(cyl(x,y,1.2,-1,low+1)).cut(cyl(x,y,2.2,-1,2.)))
    front=front.union(cyl(x,y,d.POST/2,high,14.)).cut(cyl(x,y,.8,high-1,12.65))

# Re-extrude KiCad's real planar profile including every NPTH. A board-only
# STEP can omit outer metallization. The print gauge needs full nominal T.
pcb=root/'hardware/mainboard/mainboard-P1.kicad_pcb'
run(['kicad-cli','pcb','export','step','--board-only','--user-origin','67.5x136mm',
     '-f','-o',str(out/'board.step'),str(pcb)],check=True)
ref=cq.importers.importStep(str(out/'board.step')).faces('<Z').val()
assert len(ref.innerWires()) == 4
gauge=cq.Workplane(obj=cq.Solid.extrudeLinear(ref.outerWire(),ref.innerWires(),(0,0,high-low)))
board=gauge.translate((0,0,low))
target=block(*d.PCB,d.CORNER)
for x,y in d.HOLES:
    target=target.cut(cyl(x,y,d.BORE/2,low-1,high+1))
assert board.cut(target).val().Volume()+target.cut(board).val().Volume() < .002

def save(obj,name,step=False,quality=.16):
    s=obj.val()
    assert s.isValid() and len(s.Solids())==1, name
    bb=s.copy(mesh=False).BoundingBox()
    print(name, 'mm', *(round(i,3) for i in (bb.xlen,bb.ylen,bb.zlen)), 'cm3',round(s.Volume()/1000,3))
    cq.exporters.export(obj,str(out/(name+'.stl')),tolerance=.025,angularTolerance=quality)
    if step:
        cq.exporters.export(obj,str(out/(name+'.step')))

save(grip,'grip-P1',True)
save(rear,'rear-P1')
# Print file has the broad front area on the bed, no reflection.
save(front.rotate((W/2,0,0),(W/2,1,0),180).translate((0,0,T)),'front-P1')
save(gauge,'board-gauge-P1',True)
# Static volume reservations. Moving parts and flex are deliberately omitted.
parts={'rear':rear, 'front':front, 'mainboard':board, 'display':block(*d.LCD)}
for name,box in d.BLOCKS.items():
    parts[name]=block(*box)
parts['JACK nose']=jack(2.85,109.,2.85)
parts['USB nose']=round_end(d.USB_X,d.USB_Z,9.3,3.5,1.6,110.,1.85)
parts['touch PCB']=xy(X,Y,12.5).circle(22).circle(8.8).extrude(.8)
for name,x,y in d.KEYS:
    parts[name]=cyl(x,y,2,high,12.2)

def clash(a,b):
    return a.val().intersect(b.val()).Volume()
def report(a,b,name):
    vol=clash(a,b)
    if vol > .0001:
        raise ValueError(f'{name}: {vol:.5f} mm^3 overlap')
for (a,u),(b,v) in combinations(parts.items(),2):
    report(u,v,a+' / '+b)
print('Passed',len(parts)*(len(parts)-1)//2,'nominal pair checks')
for name in ['display','CELL','JACK nose','USB nose','mainboard']:
    for side in ['rear','front']:
        print(name,side,'surface distance (mm)',round(parts[name].val().distance(parts[side].val()),3))

# Board with back parts enters 1.8 mm toward the top, then slides down the
# body to seat the connector noses. Test discrete poses, not a tolerance study.
moving=['mainboard','ESP32-S31','microSD','JACK','LOCK','TAD5242','USB-C','CC+ESD',
        'POWER','USB nose','JACK nose']
for offset in (1.8,1.2,.6,0):
    for name in moving:
        report(parts[name].translate((0,offset,0)),rear,f'{name} shift {offset}')
for lift in (1.,2.,3.,5.,7.,9.):
    for name in moving:
        report(parts[name].translate((0,1.8,lift)),rear,f'{name} lift {lift}')
print('Passed 10 discrete board insertion poses')

a=cq.Assembly(name='Pocket Wheel P1 - static study')
palette={'rear':(.52,.6,.7),'front':(.91,.93,.96),'mainboard':(.06,.37,.26),
         'display':(.05,.1,.15),'touch PCB':(.14,.5,.36),'CELL':(.65,.69,.72),
         'TAD5242':(.79,.5,.19),'POWER':(.7,.33,.22),'ESP32-S31':(.32,.46,.59)}
for name,part in parts.items():
    a.add(part,name=name,color=cq.Color(*palette.get(name,(.24,.28,.34))))
a.export(str(out/'fit-P1.step'))
reopened=cq.importers.importStep(str(out/'fit-P1.step'))
assert len(reopened.solids().vals())==len(parts) and reopened.val().isValid()
print('Valid STEP round trip with',len(parts),'solids')

# Low-material comparison cut directly through the two STEP bodies. Fill only
# the screen relief so that surface details do not bias the side comparison.
samples=[]
for i,source in enumerate([root/'mechanical/grip-P0.step',out/'grip-P1.step']):
    s=cq.importers.importStep(str(source))
    s=s.intersect(block(0,18,W,28,-1,T+1)).union(block(4,18,W-8,28,T-2,T))
    s=s.rotate((0,0,0),(1,0,0),90).translate((0,T+19*i,-(H-46)))
    for cx in ([X] if i==0 else [X-2.5,X+2.5]):
        s=s.cut(cq.Workplane('XY',origin=(cx,7.5+19*i,27.)).circle(1.3).extrude(2))
    assert s.val().isValid() and len(s.solids().vals())==1
    samples.append(s.val())
cq.exporters.export(cq.Compound.makeCompound(samples),str(out/'grip-samples-P0-P1.stl'),
                   tolerance=.02,angularTolerance=.12)
