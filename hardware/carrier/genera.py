"""Rigenera la bozza KiCad e la tabella di cablaggio, senza dipendenze."""
from pathlib import Path
import csv
root = Path(__file__).resolve().parent
items = []
nets = {}
wires = []
holes = []
def label(msg,x,y,size=1):
    return f'(gr_text "{msg}" (at {x} {y}) (layer "F.SilkS") (effects (font (size {size} {size}) (thickness 0.15))))'
def part(ref,value,x,y,names,rows=False,pitch=2.54):
    names=names.split()
    n=len(names)
    items.append(f'(footprint "Grammo:{value}" (layer "F.Cu") (at {x} {y})')
    for kind,txt,dy in [('reference',ref,-2.4),('value',value,-4.5)]:
        items.append(f'(fp_text {kind} "{txt}" (at {7.62 if rows else 0} {dy}) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))')
    for i,name in enumerate(names):
        right=rows and i>=n//2
        dx=15.24 if right else 0
        dy=round((n-1-i if right else i)*pitch,2)
        holes.append((x+dx,y+dy))
        net='' if name=='-' else f'(net {nets.setdefault(name,len(nets)+1)} "{name}")'
        shape='rect' if not i else 'circle'
        items.append(f'(pad "{i+1}" thru_hole {shape} (at {dx} {dy}) (size 1.8 1.8) (drill 1) (layers "*.Cu" "*.Mask") {net})')
        wires.append([ref,value,i+1,name,round(x+dx,2),round(y+dy,2)])
    items.append(')')
    if rows:
        items.extend([label(ref+' '+value,x+7.62,y+7),label('USB ^',x+7.62,y+2)])
    else:
        items.append(label(ref+' '+value,x+4,y-2.7,.85))
part('U1','Seed3',99,53,'- - - - - - READY CS SCK MISO MOSI - - TX RX IN_L IN_R OUT_L OUT_R GND VA3 AUX ENC_A ENC_B PUSH - - - - - - - - - - - - VD3 SYS GND',True)
part('U2','XIAO',70,54,'CS READY - - - - - - SCK MISO MOSI - GND VX',True)
part('J1','BOOST',57,65,'SYS GND EN')
part('J2','OFF',57,80,'EN GND')
part('J3','PRE',80,91,'SYS GND IN_L IN_R')
part('J4','LINE',68,91,'OUT_L GND OUT_R')
part('J5','PRESET',132,82,'ENC_A ENC_B PUSH GND')
part('J6','ADC',132,97,'VA3 AUX GND')
part('J7','UART',90,84,'TX RX GND')
part('D1','1N5819',72,76,'SYS VX',pitch=10.16)
part('C1','220u',60,91,'SYS GND',pitch=3.5)
part('C2','100n',90,55,'VX GND')
part('R1','10k',122,62,'VD3 CS',pitch=10.16)
part('R2','10k',133,62,'READY GND',pitch=10.16)
items.extend([label('GrammoDSP   /   A0   /   UNROUTED',96,110,1.3),label('K',74.1,86.16),label('+',57.8,91)])
for x in [54,146]:
    for y in [54,111]:
        items.append(f'(footprint "Grammo:M3" (layer "F.Cu") (at {x} {y}) (pad "" np_thru_hole circle (at 0 0) (size 3.2 3.2) (drill 3.2) (layers "*.Cu" "*.Mask")))')
assert all(51<x<149 and 51<y<114 and all((x-a)**2+(y-b)**2>4 for a,b in holes[:i]) for i,(x,y) in enumerate(holes))
header = """(kicad_pcb (version 20221018) (generator grammodsp)
(general (thickness 1.6)) (paper "A4")
(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (36 "B.SilkS" user "b.silkscreen") (37 "F.SilkS" user "f.silkscreen") (38 "B.Mask" user) (39 "F.Mask" user) (44 "Edge.Cuts" user) (49 "F.Fab" user))
(setup (pad_to_mask_clearance 0))
(gr_rect (start 50 50) (end 150 115) (stroke (width 0.1) (type default)) (fill none) (layer "Edge.Cuts"))
(net 0 "")"""
(root/'carrier.kicad_pcb').write_text('\n'.join([header,*[f'(net {i} "{s}")' for s,i in nets.items()],*items,')','']))
with (root/'cablaggio.csv').open('w',newline='') as f:
    csv.writer(f,lineterminator='\n').writerows([['Ref','Parte','Pin','Rete','X_mm','Y_mm'],*wires])
