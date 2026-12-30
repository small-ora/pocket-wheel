"""P2 section and estimate plate. Run after render.py -- --p2 and compare.py."""
from pathlib import Path
from base64 import b64encode
import csv
from subprocess import run
import p1,p2
root=Path(__file__).resolve().parents[1]
b=root/'build/p2'
def table(path):
    with path.open(encoding='utf-8') as f:
        return list(csv.reader(f))[1:]
old,new,delta=map(float,table(b/'mass-P2.csv')[-1][-3:])
price={r[0]:int(r[1]) for r in table(root/'hardware/budget-P2.csv')}
run(['convert',str(b/'study.png'),'-sampling-factor','4:4:4','-quality','91',str(b/'study.jpg')], check=True)
pic=b64encode((b/'study.jpg').read_bytes()).decode('ascii')
ink,mid,light,teal,paper='#142F42','#435E70','#B2C5CA','#087360','#F6F9F9'
v=[f'''<svg width="1440" height="1160" viewBox="0 0 1440 1160" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<style>text {{font-family:"Noto Sans CJK SC","Microsoft Yahei",sans-serif}}</style>
<title>Pocket Wheel P2 · 轻薄方案</title>
<rect width="1440" height="1160" fill="{paper}"/>
<defs><clipPath id="cut"><rect x="48" y="148" width="858" height="633" rx="19"/></clipPath></defs>
<image x="48" y="148" width="858" height="633" clip-path="url(#cut)" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{pic}"/>''']
def txt(x,y,s,z=24,c=ink,weight=400,a='start'):
    v.append(f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-size="{z}" font-weight="{weight}">{s}</text>')
def line(x1,y1,x2,y2,c=light,sw=1.4):
    v.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="{sw}"/>')
txt(48,52,'POCKET WHEEL    /    P2',24,teal,700)
txt(46,111,'轻薄版机身与电池布局',46,ink,700)
txt(1390,52,'B 方案 · TAD5242',24,mid,500,'end')
txt(1390,109,'65 × 112 × 13.2 mm',35,ink,700,'end')
txt(48,823,'左侧为试握件，右侧为卸下后盖的布局示意。银色大块为电池预留空间。',22,mid)
txt(956,182,'电池容量目标',25,mid,500)
txt(954,246,'1,500 mAh',53,ink,700)
txt(956,293,'电池包限厚 4.5 mm，含保护板',25,mid)
line(956,330,1390,330)
txt(956,378,'外壳、板材和绝缘片合计',25,mid,500)
txt(954,440,f'预计减轻 {delta:.1f} g',45,teal,700)
txt(956,487,f'{old:.1f} g  →  {new:.1f} g　仅比较结构件',24,mid)
line(956,526,1390,526)
txt(956,578,'首台预算目标',25,mid,500)
txt(954,642,f'¥{price["合计"]}  /  台',51,ink,700)
txt(956,691,'屏幕及连接件 20 元，外壳 25 元',24,mid)
txt(956,733,'含 42 元运费和返工预留',24,mid)
txt(956,773,'尚未取得整单报价',22,mid)
line(48,854,1392,854)
txt(48,912,'P1   /   15.0 mm',31,ink,700)
txt(756,912,'P2   /   13.2 mm',31,teal,700)
txt(1390,912,'厚度减少 12%',26,teal,700,'end')
def section(d,x,c,fill,caption):
    t,w,r,f=d.T,d.W,d.BACK,d.FRONT
    v.append(f'<g transform="translate({x} {1090-t*9.52}) scale(9.52)">')
    path=(f'M {f} 0 H {w-f} A {f} {f} 0 0 1 {w} {f} V {t-r} A {r} {r} 0 0 1 {w-r} {t} '
          f'H {r} A {r} {r} 0 0 1 0 {t-r} V {f} A {f} {f} 0 0 1 {f} 0 Z')
    v.append(f'<path d="{path}" fill="{fill}" stroke="{c}" stroke-width=".26"/>')
    cy=t-d.JACK_Z
    v.append(f'<circle cx="{d.JACK_X}" cy="{cy}" r="{d.JACK_DIA/2}" fill="{ink}"/>')
    v.append(f'<rect x="{d.USB_X-d.USB_W/2}" y="{t-d.USB_Z-d.USB_H/2}" width="{d.USB_W}" height="{d.USB_H}" rx="2" fill="{ink}"/>')
    txt(50.6,t/2+1.0,caption,3.05,c,700,'middle')
    v.append('</g>')
section(p1,48,mid,'#E0E8ED','壁厚 1.4')
section(p2,756,teal,'#D3ECE6','壁厚 1.2')
txt(48,1135,'等比例底部轮廓  ·  左为 3.5 mm 耳机孔，中间为 USB-C',21,mid)
txt(1390,1135,'开口按占位设计，待核对实际插座',21,mid,400,'end')
v.append('</svg>')
(b/'layout-P2.svg').write_text('\n'.join(v),encoding='utf-8')
run(['inkscape',str(b/'layout-P2.svg'),'--export-filename='+str(b/'Pocket-Wheel-P2.png')],check=True)
