#!/usr/bin/python3
"""Generate a P1 or P2 mechanical master board. KiCad 10 Python bindings.
Writes to build/ by default so future routed boards cannot be clobbered.
"""
import shutil
from math import cos, sin, radians, pi
import pcbnew as k
from revision import d, root, out, rev, slim
shutil.copy(root/f'hardware/mainboard/mainboard-{rev}.kicad_pro', out)
M = k.FromMM
B = k.BOARD()
B.SetCopperLayerCount(4)
B.GetDesignSettings().SetBoardThickness(M(round(d.PCB[5]-d.PCB[4], 3)))
F, R, U = k.F_Fab, k.B_Fab, k.Dwgs_User

def pt(x, y):
    return k.VECTOR2I(M(67.5+x), M(24+y))

def primitive(kind, layer, w=.12):
    s = k.PCB_SHAPE(B)
    s.SetShape(kind)
    s.SetLayer(layer)
    s.SetWidth(M(.05 if layer == k.Edge_Cuts else w))
    return s

def label(t, x, y, layer=U, h=1.):
    a = k.PCB_TEXT(B)
    a.SetText(t)
    a.SetLayer(layer)
    a.SetMirrored(layer == R)
    a.SetTextSize(k.VECTOR2I(M(h), M(h)))
    a.SetTextThickness(M(min(.16, h*.16)))
    a.SetPosition(pt(x, y))
    B.Add(a)

def circle(x, y, radius, layer):
    s = primitive(k.SHAPE_T_CIRCLE, layer)
    s.SetCenter(pt(x, y))
    s.SetEnd(pt(x+radius, y))
    B.Add(s)

def rect(x, y, w, h, layer, r=0.):
    for j, (cx, cy) in enumerate(((x+w-r,y+r), (x+w-r,y+h-r),
                                  (x+r,y+h-r), (x+r,y+r))):
        def point(a):
            theta = radians(90*j+a)
            return pt(cx+r*sin(theta), cy-r*cos(theta))
        s = primitive(k.SHAPE_T_SEGMENT, layer)
        s.SetStart([pt(x+r,y), pt(x+w,y+r), pt(x+w-r,y+h), pt(x,y+h-r)][j])
        s.SetEnd(point(0))
        B.Add(s)
        if r:
            s = primitive(k.SHAPE_T_ARC, layer)
            s.SetArcGeometry(point(0), point(45), point(90))
            B.Add(s)

def keepout(name, corners, layers, routing, components, x0=0., y0=0.):
    z = k.ZONE(B)
    z.SetIsRuleArea(True)
    z.SetZoneName(name)
    ls = k.LSET()
    for layer in layers:
        ls.AddLayer(layer)
    z.SetLayerSet(ls)
    z.SetDoNotAllowPads(components)
    z.SetDoNotAllowFootprints(components)
    z.SetDoNotAllowTracks(routing)
    z.SetDoNotAllowVias(routing)
    z.SetDoNotAllowZoneFills(routing)
    for xy in corners:
        z.AppendCorner(pt(*xy), -1)
    if routing:
        # Allow only the central NPTH inside the keepout.
        z.NewHole()
        for i in range(32):
            theta = -pi*i/16
            z.AppendCorner(pt(x0+1.23*cos(theta),y0+1.23*sin(theta)), 0)
    B.Add(z)

def mount(i, x, y):
    f = k.FOOTPRINT(B)
    f.SetPosition(pt(x,y))
    f.SetReference('H'+str(i))
    f.SetValue('M2_NPTH_2.3mm')
    f.SetAttributes(k.FP_EXCLUDE_FROM_BOM | k.FP_EXCLUDE_FROM_POS_FILES)
    f.Reference().SetVisible(False)
    f.Value().SetVisible(False)
    B.Add(f)
    q = k.PAD(f)
    q.SetAttribute(k.PAD_ATTRIB_NPTH)
    q.SetLayerSet(k.PAD.UnplatedHoleMask())
    q.SetPosition(pt(x,y))
    q.SetShape(k.PAD_SHAPE_CIRCLE)
    q.SetSize(k.VECTOR2I(M(d.BORE), M(d.BORE)))
    q.SetDrillSize(q.GetSize())
    f.Add(q)
    f.SetLocked(True)
    circle(x, y, d.POST/2, U)
    # Circumscribe the no-copper diameter. Prevent contacts with the bosses.
    radius = d.KEEP/2/cos(pi/48)
    poly = [(x+radius*cos(i*pi/24),y+radius*sin(i*pi/24)) for i in range(48)]
    keepout('POST_'+str(i), poly, [k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu], True, True, x, y)

rect(*d.PCB[:4], k.Edge_Cuts, d.CORNER)
if slim:
    x,y,w,h,r = d.RELIEF
    rect(x,y,w,h,k.Edge_Cuts,r)
    label('THROUGH CUT   32 x 18   R3',x+w/2,y+h/2,U,.95)
    rect(*d.GUARD[:4],U)
rect(0,0,d.W,d.H,U,d.PLAN)
for i,xy in enumerate(d.HOLES, 1):
    mount(i,*xy)
rect(*d.LCD[:4], F)
rect(*d.AA, F)
rect(*d.WINDOW, F, .8)
label('LCD   320 x 240', d.AA[0]+d.AA[2]/2, d.AA[1]+d.AA[3]/2, F, 1.3)
label('FPC >', 60.5 if slim else 58.6, d.AA[1]+d.AA[3]/2, F, .85)
for r in (23.3,22.,8.8,8.):
    circle(d.X,d.Y,r,F)
for name,x,y in d.KEYS:
    circle(x,y,2.,F)
    label(name,x,y+3.4,F,.85)
for name,(x,y,w,h,b,t) in d.BLOCKS.items():
    rect(x,y,w,h,R)
    label(name,x+w/2,y+h/2+(2.5 if name=='ESP32-S31' else 0),R,
          min(.95,(w-1)/len(name)))
    if name=='CELL':
        keepout('NO_BACK_PARTS_UNDER_CELL', [(x,y),(x+w,y),(x+w,y+h),(x,y+h)],
                [k.B_Cu], False, True)
rect(*d.ANT, R)
label('ANT', d.X, 7.8, R)
label(f'{rev}   /   B   /   4L   1.60   /   NOT ROUTED',d.X,-4,U,1.4)
label('60 x 99   R5.5    /    4 x NPTH 2.30',d.X,116,U,1.2)
B.BuildConnectivity()
k.SaveBoard(str(out/f'mainboard-{rev}.kicad_pcb'),B)
