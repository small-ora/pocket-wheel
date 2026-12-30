"""Recompute P1/P2 structure-only mass and budgets from the released STEP and CSV.
Run at the project root. Pass --built for an uncommitted P2 assembly in build/p2.
"""
from pathlib import Path
import csv,sys
import cadquery as cq
root=Path(__file__).resolve().parents[1]
out=root/'build/p2'
out.mkdir(exist_ok=True,parents=True)

def volumes(path):
    solids=cq.importers.importStep(str(path)).solids().vals()
    def volume(w,h,n):
        chosen=[s for s in solids if abs(s.BoundingBox().xlen-w)<.04 and
                abs(s.BoundingBox().ylen-h)<.04]
        assert len(chosen)==n,(path,w,h,len(chosen))
        return sum(s.Volume() for s in chosen)/1000
    return [volume(65,112,2),volume(60,99,1),volume(36,22,int('P2' in path.name))]

def budgets(file):
    with (root/'hardware'/file).open(encoding='utf-8') as f:
        rows=list(csv.reader(f))[1:]
    data={r[0]:int(r[1]) for r in rows}
    assert sum(list(data.values())[:-1])==data['合计']
    return data

def compare():
    v1=volumes(root/'mechanical/P1/fit-P1.step')
    v2=volumes(out/'fit-P2.step' if '--built' in sys.argv else root/'mechanical/P2/fit-P2.step')
    a,b=budgets('budget.csv'),budgets('budget-P2.csv')
    assert {k:a[k]-b[k] for k in a if a[k]!=b[k]}=={'彩屏':20,'外壳':15,'合计':35}
    # Compare constant material assumptions. No copper, components or adhesive.
    density=(1.15,1.85,1.39)
    def mass(v):
        return sum(vol*rho for vol,rho in zip(v,density))
    m1,m2=mass(v1),mass(v2)
    with (out/'mass-P2.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['结构件','假设密度_g每立方厘米','P1体积_cm3','P2体积_cm3','P1估重_g','P2估重_g','减重_g'])
        for label,rho,x,y in zip(['前后壳','FR4等效板材','绝缘片'],density,v1,v2):
            w.writerow([label,rho,round(x,4),round(y,4),round(x*rho,3),round(y*rho,3),round((x-y)*rho,3)])
        w.writerow(['合计（不含电池等其余部件）','','','',round(m1,3),round(m2,3),round(m1-m2,3)])
    return m1,m2,a,b
if __name__=='__main__':
    x,y,a,b=compare()
    print('Structural subtotal (g):',x,y,'delta',x-y)
    print('Budget (CNY):',a['合计'],b['合计'])
