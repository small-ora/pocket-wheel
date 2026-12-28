"""Generate a dimensioned SVG plate using the actual Blender view and P1 datums.
Run after render.py. No linked assets are needed to read the resulting SVG.
"""
from pathlib import Path
from base64 import b64encode
from subprocess import run
import p1 as d
out=Path(__file__).resolve().parents[1]/'build'
run(['convert',str(out/'study.png'),'-sampling-factor','4:4:4','-quality','91',
     str(out/'study.jpg')],check=True)
render=b64encode((out/'study.jpg').read_bytes()).decode('ascii')
paper,ink,muted,teal,line='#F7F9F9','#122F40','#485F70','#087966','#ADBEC4'
svg=[f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
 width="1440" height="1150" viewBox="0 0 1440 1150">
 <style>text {{font-family:"Noto Sans CJK SC","Microsoft YaHei",sans-serif}}</style>
 <rect width="1440" height="1150" fill="{paper}"/>
 <defs><clipPath id="photo"><rect x="48" y="146" width="856" height="631.3" rx="22"/></clipPath></defs>
 <image x="48" y="146" width="856" height="631.3" preserveAspectRatio="xMidYMid slice" clip-path="url(#photo)" xlink:href="data:image/jpeg;base64,{render}"/>''']
def text(x,y,t,size=23,c=ink,a='start',bold=False):
    svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" text-anchor="{a}" font-weight="{700 if bold else 400}">{t}</text>')
def path(p,c=line,w=1.6,fill='none',other=''):
    svg.append(f'<path d="{p}" stroke="{c}" stroke-width="{w}" fill="{fill}" {other}/>')
def rect(x,y,w,h,r=0,bg='none',edge='none',width=.2,other=''):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{bg}" stroke="{edge}" stroke-width="{width}" {other}/>')
def dot(x,y,r,bg,edge='none',width=.2):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{bg}" stroke="{edge}" stroke-width="{width}"/>')
text(49,51,'POCKET WHEEL    /    P1',21,teal,bold=True)
text(48,110,'圆弧握持外壳与主板布局',44,ink,bold=True)
text(1391,53,'B 方案暂定     /     结构验证     /     单位 mm',22,muted,'end')
text(1391,109,'机身  65 × 112 × 15       主板  60 × 99 × 1.6',27,ink,'end',True)
text(49,823,'左图为一体试握件，右图为分体试装壳。颜色仅作区分。',23,muted)
text(1168,823,'主板背面占位 · 从正面透视',23,muted,'middle')
svg.append('<g transform="translate(971 155) scale(5.52)">')
rect(0,0,d.W,d.H,d.PLAN,'#EEF1F2','#8CA1AE',.27,'stroke-dasharray="1,0.7"')
rect(*d.PCB[:4],d.CORNER,'#D3E7E2',teal,.42)
# top dimension
path('M2.5 9V3 M62.5 9V3 M2.5 5 H19 M46 5 H62.5',muted,.21)
text(11,3.95,'60',3.5,ink,'middle',True)
path('M63.5 11 H72 M63.5 110 H72 M70 11 V56 M70 65 V110',muted,.21)
text(70,61.9,'99',3.8,ink,'middle',True)
for name,(x,y,w,h,b,t) in d.BLOCKS.items():
    colors={'TAD5242':('#FFDEAD','#A7590C'),'POWER':('#FFE6D4','#97512D'),
            'CELL':('#F8FCFB','#628B82'),'ESP32-S31':('#2B5565','#193C4D')}
    bg,edge=colors.get(name,('#F5F8F9','#52717C'))
    rect(x,y,w,h,min(1.,w/5),bg,edge,.21)
    cx=x+w/2
    if name=='CELL':
        text(cx,y+27,'电池预留',4.3,ink,'middle',True)
        text(cx,y+33.6,'45 × 58 × 5.3',3.65,muted,'middle')
    elif name=='ESP32-S31':
        text(cx,y+13.,'ESP32',3.7,'white','middle',True)
        text(cx,y+18.2,'S31',3.7,'white','middle',True)
    elif name=='TAD5242':
        text(cx,y+4.9,'TAD',2.62,'#7E430C','middle',True)
        text(cx,y+8.4,'5242',2.62,'#7E430C','middle',True)
    else:
        title,sz={'JACK':('3.5',2.9),'microSD':('TF 卡',3.5),'LOCK':('键',2.9),
                  'POWER':('电源',3.2),'CC+ESD':('CC',2.4),'USB-C':('USB',2.8)}[name]
        text(cx,y+h/2+sz*.37,title,sz,ink,'middle',True)
rect(*d.ANT,.7,'#C1ECE3',teal,.22)
text(32.5,8.86,'天线',3.1,teal,'middle',True)
for x,y in d.HOLES:
    dot(x,y,d.KEEP/2,'#B0D1CB',teal,.18)
    dot(x,y,d.BORE/2,paper,ink,.21)
svg.append('</g>')
path('M48 859H1392')
text(48,916,'P0   原截面',29,ink,bold=True)
text(760,916,'P1   新截面',29,teal,bold=True)
text(1390,915,'左右对称，侧面直段 6.0',23,teal,'end')
text(664,915,'正面朝上',22,muted,'end')
for i,left in enumerate([48,760]):
    svg.append(f'<g transform="translate({left} 946) scale(9.55)">')
    if i==0:
        path('M1.6 0 H63.4 A1.6 1.6 0 0 1 65 1.6 V14.2 L64.2 15 H.8 L0 14.2 V1.6 A1.6 1.6 0 0 1 1.6 0 Z',
             '#728B99',.26,'#E1E8ED')
    else:
        path('M3.2 0 H61.8 A3.2 3.2 0 0 1 65 3.2 V9.2 A5.8 5.8 0 0 1 59.2 15 H5.8 A5.8 5.8 0 0 1 0 9.2 V3.2 A3.2 3.2 0 0 1 3.2 0 Z',
             teal,.26,'#CEEAE5')
        for dx in [0,65]:
            svg.append(f'<g transform="translate({dx} 0) scale({1 if dx==0 else -1} 1)">')
            path('M3.2 0 A3.2 3.2 0 0 0 0 3.2 M0 9.2 A5.8 5.8 0 0 0 5.8 15',teal,.56)
            path('M0 3.2 H3.2 V0 M0 9.2 H5.8 V15',teal,.12,'none','stroke-dasharray=".42 .25"')
            dot(3.2,3.2,.19,teal)
            dot(5.8,9.2,.19,teal)
            svg.append('</g>')
    text(32.5,6.28,['正面圆角   R1.6','正面圆弧   R3.2'][i],2.9,ink,'middle',True)
    text(32.5,11.43,['背面倒角   0.8 × 45°','背面圆弧   R5.8'][i],2.9,[muted,teal][i],'middle',True)
    svg.append('</g>')
text(48,1130,'截面仅示外轮廓。固定孔、屏幕与接口以试装模型为准。',20,muted)
text(1390,1130,'主板尚未布线，不能投板',20,muted,'end')
svg.append('</svg>')
(out/'layout-P1.svg').write_text(''.join(svg),encoding='utf8')
run(['inkscape',str(out/'layout-P1.svg'),'--export-filename='+str(out/'Pocket-Wheel-P1.png')],check=True)
