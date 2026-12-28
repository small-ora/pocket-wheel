"""P1 shared mechanical datums, in mm.
x right, y down the front face, z from rear to front. All boxes are
(left, top, width, height, rear_z, front_z). Nominal envelope study only.
"""
W, H, T = 65., 112., 15.
PLAN, BACK, FRONT = 8., 5.8, 3.2
WALL, SPLIT = 1.4, 10.5
PCB = (2.5, 11., 60., 99., 8., 9.6)
CORNER = 5.5
HOLES = [(x, y) for y in (59.5, 91.5) for x in (6.5, 58.5)]
BORE, POST, KEEP = 2.3, 5.2, 5.8
# ER-TFT024IPS-3, no touch, flex exits to the right.
LCD = (2.77, 12.8, 59.46, 42.72, 10.8, 13.1)
AA = (LCD[0]+2.9, LCD[1]+3., 48.96, 36.72)
GLASS = (4.7, AA[1]+AA[3]/2-20.1, 55.6, 40.2)
WINDOW = (AA[0]-.5, AA[1]-.5, AA[2]+1., AA[3]+1.)
X, Y = W/2, 80.5
KEYS = [('OK', X, Y), ('BACK', X, Y-16), ('PLAY', X, Y+16),
        ('PREV', X-16, Y), ('NEXT', X+16, Y)]
JACK_X, JACK_Z, JACK_DIA = 12.5, 5.0, 6.4
USB_X, USB_Z, USB_W, USB_H = X, 6.2, 10.4, 4.4
SIDE_Y, SIDE_Z = 69.5, 6.6
# Reserved cuboids, not manufacturer models or approved footprints.
BLOCKS = {
    'ESP32-S31': (23.5, 4.8, 18., 25.5, 4.9, 8.),
    'microSD': (4., 14., 16., 15., 5.8, 8.),
    'CELL': (10., 32., 45., 58., 2.1, 7.4),
    'LOCK': (2.5, SIDE_Y-4., 5.2, 8., 5.2, 8.),
    'JACK': (JACK_X-4., 95.5, 8., 13.5, 3., 8.),
    'TAD5242': (18., 91.5, 9., 12., 5.4, 8.),
    'USB-C': (USB_X-5., 102., 10., 8., 4.45, 8.),
    'CC+ESD': (38.5, 101., 5.5, 7., 6., 8.),
    'POWER': (45.5, 96.5, 11.5, 12., 4., 8.),
}
ANT = (BLOCKS['ESP32-S31'][0], BLOCKS['ESP32-S31'][1], 18., 6.)
assert ANT[1]+ANT[3] <= PCB[1]
assert round(LCD[1]-ANT[1]-ANT[3],3) >= 2.
assert abs(PCB[5]-PCB[4]-1.6) < 1e-6 and all(10 <= v <= 100 for v in PCB[2:4])
