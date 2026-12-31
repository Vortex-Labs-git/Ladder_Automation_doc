"""Draws the cabinet views as SVG. 1 unit = 1 mm. Run: python3 docs/cabinet/draw.py"""
import os
from html import escape
OUT = os.path.dirname(os.path.abspath(__file__))
CUT, ON, PRE, SIG, NEU = '#f6c9b8', '#bfdcf5', '#ffe39a', '#cfe8cf', '#e4e6e8'
INK, MUTE = '#1b1f23', '#555c63'

class S:
    def __init__(s, w, h, title):
        s.w, s.h, s.b, s.title = w, h, [], title
        s.b.append(f'<rect width="{w}" height="{h}" fill="#fff"/>')
        s.t(40, 52, title, 32, a='start', bold=1)
    def r(s, x, y, w, h, f='#fff', st=INK, sw=1.5, dash=0, rx=3):
        d = ' stroke-dasharray="7 5"' if dash else ''
        s.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}"{d}/>')
    def t(s, x, y, txt, sz=18, a='middle', bold=0, c=INK, rot=0):
        tr = f' transform="rotate(-90 {x} {y})"' if rot else ''
        s.b.append(f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="{a}" fill="{c}"{" font-weight=\"700\"" if bold else ""}{tr}>{escape(txt)}</text>')
    def l(s, x1, y1, x2, y2, c=INK, w=3, arrow=1, dash=0):
        s.b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{" marker-end=\"url(#a)\"" if arrow else ""}{" stroke-dasharray=\"8 6\"" if dash else ""}/>')
    def dev(s, x, y, w, h, f, lines, sz=18, dash=0):
        s.r(x, y, w, h, f, dash=dash)
        y0 = y + h/2 - (len(lines)-1)*sz*.6 + sz*.35
        for i, q in enumerate(lines): s.t(x+w/2, y0+i*sz*1.2, q, sz if i == 0 else sz-3, bold=i == 0)
    def mcb(s, x, y, w, f, tag, dash=0):
        s.r(x, y, w, 100, f, dash=dash); s.t(x+w/2+5, y+50, tag, 14, rot=1, bold=1)
    def duct(s, x, y, w, h, txt=''):
        s.r(x, y, w, h, '#f3f4f5', '#9aa1a8', 1)
        if txt: s.t(x+w/2, y+h/2+5, txt, 15, c=MUTE)
    def legend(s, x, y, items):
        for f, txt in items:
            s.r(x, y-17, 26, 20, f); s.t(x+34, y, txt, 18, a='start'); x += 60 + len(txt)*9.3
    def save(s, name):
        open(os.path.join(OUT, name), 'w').write(
          f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" font-family="Arial, Helvetica, sans-serif" role="img" aria-label="{escape(s.title)}">'
          '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'
          + '\n'.join(s.b) + '</svg>\n')

LEG = [(PRE, 'Live until main switch is off'), (CUT, 'Off after emergency stop'), (ON, 'Stays on after emergency stop')]

def board1():
    s = S(1420, 2010, 'Board 1: power cabinet, 800 x 1800 x 400 mm, doors open')
    s.legend(40, 92, LEG)
    X, Y = 40, 130
    s.r(X, Y, 800, 1800, '#fafafa', sw=5); s.r(X+45, Y+45, 710, 1710, '#fff', '#9aa1a8', 1)
    x0 = X+105
    s.t(X+400, Y+34, 'TOP SECTION: 220 V / 400 V AC', 21, bold=1)
    s.duct(X+52, Y+110, 42, 945); s.t(X+79, Y+580, '220 V cables', 16, rot=1, c=MUTE)
    s.duct(X+706, Y+110, 42, 945); s.t(X+733, Y+580, '24 V coils, RS485', 16, rot=1, c=MUTE)
    s.t(X+400, Y+92, 'keep 100 mm free above and below the VFDs', 16, c=MUTE)
    for i, p in enumerate('AB'):
        x = x0 + i*300
        s.dev(x, Y+130, 80, 200, CUT, [f'EMI_{p}', 'filter'])
        s.dev(x+92, Y+115, 190, 260, CUT, [f'S_VFD_{p}', 'spindle VFD', '2.2 kW, HS320'], 22)
    s.duct(x0, Y+470, 590, 38, 'cable duct')
    # main row
    y = Y+535; x = x0
    for w, f, ln in ((46, PRE, ['IN']), (74, PRE, ['CB_MAIN', '40 A']), (48, PRE, ['SPD', 'fuse']), (74, PRE, ['SPD_MAIN', 'surge']), (126, PRE, ['EM_MAIN', 'energy meter']), (84, PRE, ['K1', 'contactor']), (84, CUT, ['K2', 'contactor'])):
        s.dev(x, y, w, 105, f, ln, 13.5 if w == 74 else 17, dash=ln[0] == 'SPD' and ln[1] == 'fuse'); x += w+9
    s.duct(x0, Y+665, 590, 38, 'cable duct')
    # distribution row
    y = Y+745; x = x0
    groups = [('Plate A, L1', CUT, [('RCCB_A', 36), ('CB_S_VFD_A', 19), ('CB_RVT_A', 19)]),
              ('Plate B, L2', CUT, [('RCCB_B', 36), ('CB_S_VFD_B', 19), ('CB_RVT_B', 19)]),
              ('Motor supplies, L3', CUT, [('RCCB_M', 36)]+[(f'CB_PSU_{i}', 19) for i in (1, 2, 3, 4, 8)]),
              ('Controls, L3', ON, [('RCCB_C', 36), ('CB_PC', 19), ('CB_CTRL', 19)]),
              ('Bed motor, later', '#fff', [('RCCB_BED', 72), ('CB_BED', 54)])]
    for name, f, items in groups:
        w = sum(i[1] for i in items); s.t(x+w/2, y-10, name if w > 100 else name.split(',')[0], 15, bold=1)
        for tag, wd in items: s.mcb(x, y, wd, f, tag, dash=tag in ('CB_PSU_8', 'RCCB_BED', 'CB_BED')); x += wd
        x += 26
    s.duct(x0, Y+865, 590, 38, 'cable duct')
    for i, n in enumerate(('N_A', 'N_B', 'N_M', 'N_C')): s.dev(x0+i*150, Y+918, 140, 34, NEU, [f'{n} neutral bar'], 15)
    s.dev(x0, Y+962, 590, 28, '#d9ead0', ['PE earth bar'], 16)
    s.dev(x0, Y+1002, 590, 48, NEU, ['Terminals out: RVT machine A, RVT machine B, pump A, pump B, PC'], 16)
    # divider
    s.r(X+3, Y+1075, 794, 14, '#8b939b', INK, 2)
    s.t(X+400, Y+1112, 'BOTTOM SECTION: DC POWER SUPPLIES', 21, bold=1)
    s.t(X+400, Y+1136, 'inputs are 220 V AC, so cover all terminals', 16, c=MUTE)
    s.duct(X+52, Y+1125, 42, 610); s.t(X+79, Y+1430, '220 V in', 16, rot=1, c=MUTE)
    s.duct(X+706, Y+1125, 42, 610); s.t(X+733, Y+1430, 'DC out', 16, rot=1, c=MUTE)
    for i, (a, b, c) in enumerate((('PSU_1', '70 V 12 A', 'X motor'), ('PSU_2', '48 V 16 A', 'Y motors'), ('PSU_3', '70 V 12 A', 'Z_A motors'), ('PSU_4', '70 V 12 A', 'Z_B motors'))):
        s.dev(x0+i*155, Y+1155, 125, 230, CUT, [a, b, c], 21)
    s.duct(x0, Y+1410, 590, 38, 'cable duct')
    for i, (a, b, c, f, d) in enumerate((('PSU_5', '24 V 10 A', 'sensors, safety', ON, 0), ('PSU_6', '24 V 10 A', 'lights, buzzer', ON, 0), ('PSU 7', '12 V 10 A', 'MCU boards', ON, 0), ('PSU_8', '24 V', 'solenoids', CUT, 1))):
        s.dev(x0+i*155, Y+1470, 125, 160, f, [a, b, c], 20, dash=d)
    s.dev(x0, Y+1665, 590, 62, NEU, ['DC out to Board 2', '7 driver fuses, 10 A, then 24 V and 12 V terminals'], 18)
    s.l(X+2, Y+1016, X-32, Y+1016, '#c0392b', 5); s.l(X+798, Y+1695, X+836, Y+1695, '#1f6fb2', 5)
    s.t(X+400, Y+1840, 'Left side: 220 V cables only.  Right side: DC and signal cables to Board 2.', 19)
    # side view
    A = 940
    s.t(A+200, 118, 'Side view: air flow', 21, bold=1)
    s.r(A, Y, 400, 1800, '#fafafa', sw=5)
    s.r(A+22, Y+45, 10, 1710, '#8b939b'); s.t(A+16, Y+300, '', 10)
    s.r(A+3, Y+1075, 394, 14, '#8b939b', INK, 2)
    s.r(A+34, Y+115, 190, 260, CUT); s.t(A+129, Y+250, 'VFDs', 20, bold=1)
    for yy, n, f in ((535, 'main row', PRE), (745, 'breakers', CUT)): s.r(A+34, Y+yy, 90, 105, f); s.t(A+79, Y+yy+58, n, 17)
    s.r(A+34, Y+1155, 120, 230, CUT); s.t(A+94, Y+1275, 'PSU 1-4', 18, bold=1)
    s.r(A+34, Y+1470, 110, 160, ON); s.t(A+89, Y+1555, 'PSU 5-8', 18, bold=1)
    for yy, txt in ((60, 'fan, hot air out'), (985, 'filter, air in'), (1110, 'fan, hot air out'), (1690, 'filter, air in')):
        s.r(A+388, Y+yy, 22, 70 if yy != 1690 else 60, '#b8c0c8'); s.t(A+375, Y+yy+(-12 if yy in (985, 1690) else 95), txt, 16, a='end')
    G = '#2b8a5a'; R = '#c0392b'
    s.l(A+375, Y+1020, A+243, Y+1020, G, 6); s.l(A+243, Y+1000, A+243, Y+115, G, 6); s.l(A+255, Y+95, A+380, Y+95, R, 6)
    s.l(A+375, Y+1720, A+215, Y+1720, G, 6); s.l(A+215, Y+1700, A+215, Y+1170, G, 6); s.l(A+228, Y+1145, A+380, Y+1145, R, 6)
    s.t(A+200, Y+1066, 'earthed metal plate', 18, bold=1)
    s.t(A+60, Y+1840, 'back', 17); s.t(A+350, Y+1840, 'door', 17)
    s.t(40, 2000, 'Dashed = not in the parts sheet yet, or added later. Part sizes are assumed, so check them on the real parts.', 18, a='start', c=MUTE)
    s.save('board-1-power.svg')

def board2():
    s = S(900, 1480, 'Board 2: control cabinet, 800 x 1200 x 300 mm')
    s.legend(40, 92, [(CUT, 'Off after emergency stop'), (ON, 'Stays on after emergency stop')])
    X, Y = 50, 125; x0 = X+105
    s.r(X, Y, 800, 1200, '#fafafa', sw=5); s.r(X+45, Y+42, 710, 1115, '#fff', '#9aa1a8', 1)
    s.t(X+400, Y+32, 'MOTOR DRIVERS: 48 V AND 70 V DC', 20, bold=1)
    s.duct(X+52, Y+60, 42, 300); s.t(X+79, Y+210, 'DC in from Board 1', 16, rot=1, c=MUTE)
    s.duct(X+706, Y+60, 42, 300); s.t(X+733, Y+210, 'motor cables out', 16, rot=1, c=MUTE)
    for i, (n, k) in enumerate((('X', 'ZDM-2HA865'),)+tuple((n, 'YKD2608MH-DK') for n in ('Y_A', 'Y_B', 'Z_A_1', 'Z_A_2', 'Z_B_1', 'Z_B_2'))):
        x = x0+i*87; s.r(x, Y+110, 64, 170, CUT)
        s.t(x+27, Y+195, 'M_Driver_'+n, 17, rot=1, bold=1); s.t(x+50, Y+195, k, 14, rot=1, c=MUTE)
    s.duct(x0, Y+310, 590, 38, 'cable duct')
    s.r(X+3, Y+375, 794, 10, '#8b939b', INK, 2)
    s.t(X+400, Y+410, 'CONTROL: 24 V, 12 V, 5 V AND 3.3 V', 20, bold=1)
    s.duct(X+52, Y+425, 42, 620); s.t(X+79, Y+735, '24 V switched outputs', 16, rot=1, c=MUTE)
    s.duct(X+706, Y+425, 42, 620); s.t(X+733, Y+735, 'sensor cables', 16, rot=1, c=MUTE)
    y = Y+430
    s.dev(x0, y, 90, 150, ON, ['12 to 5 V', 'on the PCB'], 17)
    s.dev(x0+102, y, 130, 150, ON, ['74ACT245', '3 buffers', '21 signals'], 19)
    s.dev(x0+244, y, 190, 150, ON, ['Ctrl_A', 'STM32F407VET6', 'motion'], 24)
    s.dev(x0+446, y, 144, 150, ON, ['Ctrl_B', 'L073RZ', 'tools'], 24)
    s.duct(x0, Y+605, 590, 36, 'cable duct')
    y = Y+665
    s.dev(x0, y, 390, 110, ON, ['Optocoupler board for Ctrl_A', '30 channels: 15 proximity + 15 limit NO'], 20)
    s.dev(x0+405, y, 185, 110, ON, ['Optocouplers Ctrl_B', '10 channels'], 17)
    s.duct(x0, Y+800, 590, 36, 'cable duct')
    y = Y+860
    s.dev(x0, y, 275, 120, ON, ['Relay module for Ctrl_B', '16 channels: rivet, lights, buzzer'], 18)
    s.dev(x0+285, y, 125, 120, ON, ['Relays Ctrl_A', '4 Z locks'], 17)
    s.dev(x0+420, y, 66, 120, ON, ['RS485', 'module'], 16)
    s.dev(x0+496, y, 94, 120, '#f0a99a', ['ES_RELAY', 'safety'], 16)
    s.duct(x0, Y+1000, 590, 36, 'cable duct')
    s.dev(x0, Y+1058, 190, 75, NEU, ['Solenoids, lights', 'with 24 V fuses'], 17)
    s.dev(x0+200, Y+1058, 190, 75, NEU, ['Sensors', '15 proximity, 15 NO'], 17)
    s.dev(x0+400, Y+1058, 190, 75, '#f6d4cc', ['Safety line', '15 NC pairs, e-stops'], 17)
    s.t(X+400, Y+1230, 'Bottom: machine cables.  Left side: DC from Board 1.  Right side: motor cables.', 19)
    s.t(X+400, Y+1262, 'Door: reset button, filter below the drivers, fan at the top.  No 220 V here.', 19)
    s.t(50, 1455, 'Part sizes are assumed, so check them on the real parts.', 18, a='start', c=MUTE)
    s.save('board-2-control.svg')

def overview():
    s = S(1500, 960, 'The two cabinets and what connects them')
    def box(x, y, w, h, f, head, lines):
        s.r(x, y, w, h, f, sw=2); s.t(x+w/2, y+32, head, 21, bold=1)
        for i, q in enumerate(lines): s.t(x+w/2, y+62+i*25, q, 18)
    s.r(330, 110, 400, 760, '#fafafa', sw=5); s.t(530, 98, 'Board 1: power', 23, bold=1)
    s.r(960, 350, 360, 520, '#fafafa', sw=5); s.t(1140, 338, 'Board 2: control', 23, bold=1)
    box(350, 130, 360, 145, CUT, 'Spindle VFDs', ['S_VFD_A, S_VFD_B', 'EMI filters', 'hot air leaves at the top'])
    box(350, 288, 360, 190, PRE, 'AC distribution', ['main switch (on the door), CB_MAIN', 'surge protector, energy meter', 'K1 and K2', 'RCCBs and MCBs', 'neutral and earth bars'])
    s.r(330, 494, 400, 14, '#8b939b', INK, 2); s.t(530, 530, 'earthed metal plate', 17, c=MUTE)
    box(350, 545, 360, 140, CUT, 'Motor and solenoid supplies', ['PSU_1, PSU_2, PSU_3, PSU_4', 'PSU_8 (proposed)', 'off after emergency stop'])
    box(350, 700, 360, 150, ON, 'Control supplies', ['PSU_5, PSU_6, PSU 7', 'stay on after emergency stop'])
    box(980, 370, 320, 130, CUT, '7 motor drivers', ['X, Y_A, Y_B', 'Z_A_1, Z_A_2, Z_B_1, Z_B_2'])
    s.r(960, 512, 360, 10, '#8b939b', INK, 2)
    box(980, 535, 320, 315, ON, 'Control', ['Ctrl_A and Ctrl_B', 'buffers, optocouplers', 'relay modules, RS485', 'safety relay ES_RELAY', 'machine terminals'])
    A, D, G = '#c0392b', '#1f6fb2', '#2b8a5a'
    def link(x1, y1, x2, y2, c, up, down=''):
        s.l(x1, y1, x2, y2, c, 4); m = (x1+x2)/2; s.t(m, y1-10, up, 17, bold=1)
        if down: s.t(m, y1+24, down, 16, c=MUTE)
    link(960, 390, 730, 390, D, 'K1, K2 coils, 24 V', 'from the safety relay')
    link(960, 455, 730, 455, D, 'RS485 to the VFDs')
    link(730, 600, 960, 600, D, '70 V, 48 V, 24 V', 'fused at Board 1')
    link(730, 770, 960, 770, D, '24 V and 12 V', 'control power')
    link(40, 390, 330, 390, A, '3-phase supply', 'L1, L2, L3, N, PE')
    link(330, 200, 40, 200, A, 'Spindles and pumps', 'shielded spindle cables')
    link(330, 460, 40, 460, A, 'Rivet machines A and B, PC', '220 V')
    link(1320, 435, 1480, 435, D, 'Motors')
    link(1480, 610, 1320, 610, G, 'Sensors')
    link(1480, 685, 1320, 685, A, 'Limits, e-stops')
    link(1320, 760, 1480, 760, D, 'Solenoids, lights', 'rivet signals')
    link(1320, 830, 1480, 830, G, 'USB to PC')
    s.legend(330, 925, LEG)
    s.save('overview.svg')
board1(); board2(); overview()
