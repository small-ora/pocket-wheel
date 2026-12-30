"""P2 slim trial. Front x/right, y/down, z/back to face. Millimetres.
Box format (left, top, width, height, rear_z, front_z). Electrical blocks
are maximum reservations for a fit study, not validated component bodies.
"""
from p1 import W, H, PLAN, BORE, POST, KEEP, HOLES, CORNER, X, Y, KEYS
from p1 import JACK_X, USB_X, USB_W, USB_H, SIDE_Y, ANT
T = 13.2
BACK, FRONT = 5., 2.8
WALL, SPLIT = 1.2, 9.2
PCB = (2.5,11.,60.,99.,7.,8.6)
RELIEF = (14.,34.5,32.,18.,3.)
# Non-touch glass only. TT240TFN18A bare outline. The AA *offset* remains
# provisional until the physical sample's flex and pixel location are known.
LCD = (2.37,12.8,60.26,42.72,9.3,11.55)
AA = (8.02,15.8,48.96,36.72)
GLASS = (4.7,14.06,55.6,40.2)
WINDOW = (4.9,14.86,55.2,38.6)
JACK_Z, JACK_DIA = 4.5, 6.0
USB_Z, SIDE_Z = 5.2, 5.6
# Keep the full 45 x 58 outline class. A 4.5 mm envelope is reserved for
# the finished protected pack. Mechanical reserve is a separate constraint.
BLOCKS = {
    'ESP32-S31': (23.5,4.8,18.,25.5,3.9,7.),
    'microSD': (4.,14.,16.,15.,4.8,7.),
    'CELL': (9.7,30.9,45.6,60.2,1.8,6.3),
    'LOCK': (2.5,SIDE_Y-4,5.2,8.,4.2,7.),
    'JACK': (JACK_X-3.,97.55,6.,11.45,2.,7.),
    'TAD5242': (18.,93.5,9.,12.,4.4,7.),
    'USB-C': (USB_X-5.,102.,10.,8.,3.45,7.),
    'CC+ESD': (38.5,101.,5.5,7.,5.,7.),
    'POWER': (45.5,96.5,11.5,12.,3.,7.),
    'FPC': (56.2,26.5,5.6,15.4,5.6,7.),
}
# This film covers the cutout and extends 2 mm past each edge.
GUARD = (12.,32.5,36.,22.,6.85,7.)
assert min(BLOCKS['CELL'][4]-WALL,GUARD[4]-BLOCKS['CELL'][5]) >= .54
assert abs(PCB[5]-PCB[4]-1.6)<1e-6 and max(PCB[2:4])<=100
assert round(LCD[1]-ANT[1]-ANT[3],3)>=2. and ANT[1]+ANT[3]<=PCB[1]
assert abs(T-BACK-FRONT-5.4)<1e-6
