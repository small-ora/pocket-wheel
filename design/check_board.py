#!/usr/bin/python3
"""Audit saved KiCad projects. Read-only. No manufacturing data is exported."""
import subprocess, csv
import pcbnew as k
from revision import root, out, slim, d, rev
M=k.FromMM
for name,w,h,layers,thickness in [(f'mainboard/mainboard-{rev}',60,99,4,1.6),
                                  ('wheel/wheel-P0',44,44,2,.8)]:
    file=root/'hardware'/(name+'.kicad_pcb')
    b=k.LoadBoard(str(file))
    rules=b.GetDesignSettings()
    bb=b.GetBoardEdgesBoundingBox()
    # GetBoardEdgesBoundingBox includes half the graphic stroke on each side.
    edges=[s for s in b.GetDrawings() if s.GetLayer()==k.Edge_Cuts]
    assert all(s.GetWidth()==M(.05) for s in edges)
    assert (bb.GetWidth()-M(.05),bb.GetHeight()-M(.05)) == (M(w),M(h))
    assert min(w,h)>=10 and max(w,h)<=100
    assert b.GetCopperLayerCount()==layers and rules.GetBoardThickness()==M(thickness)
    vias=[v for v in b.GetTracks() if isinstance(v,k.PCB_VIA)]
    assert all(v.GetDrillValue()>=M(.3) and v.GetViaType()==k.VIATYPE_THROUGH for v in vias)
    if layers==4:
        assert not vias and not b.GetTracks()  # explicitly still an outline
        expected={'m_MinThroughDrill':.30, 'm_CopperEdgeClearance':.40, 'm_MinClearance':.16,
                  'm_TrackMinWidth':.16, 'm_ViasMinAnnularWidth':.15, 'm_ViasMinSize':.65}
        for key,val in expected.items():
            assert getattr(rules,key)==M(val),key
        holes=set()
        for p in b.GetPads():
            assert p.GetAttribute()==k.PAD_ATTRIB_NPTH and p.GetDrillSize()==k.VECTOR2I(M(d.BORE),M(d.BORE))
            xy=p.GetPosition()
            holes.add((xy.x,xy.y))
        assert holes=={(M(67.5+x),M(24+y)) for x,y in d.HOLES}
        if slim:
            assert len(edges)==16  # outside + one rounded aperture
            assert sum(s.GetShape()==k.SHAPE_T_ARC for s in edges)==8
        assert len(b.Zones())==5
        for z in b.Zones():
            assert z.GetIsRuleArea() and z.GetDoNotAllowPads() and z.GetDoNotAllowFootprints()
            if z.GetZoneName().startswith('POST_'):
                assert set(z.GetLayerSet().Seq())=={k.F_Cu,k.B_Cu,k.In1_Cu,k.In2_Cu}
                assert z.GetDoNotAllowZoneFills() and z.GetDoNotAllowTracks() and z.GetDoNotAllowVias()
                assert z.Outline().HoleCount(0)==1
            else:
                assert z.GetZoneName()=='NO_BACK_PARTS_UNDER_CELL' and list(z.GetLayerSet().Seq())==[k.B_Cu]
    else:
        assert len(vias)==8
    print(file.stem,w,h,thickness,'mm,',layers,'layers,',len(vias),'vias')
    subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--exit-code-violations',
                    '-o',str(out/(file.stem+'.txt')),str(file)],check=True)
expected_budget=465 if slim else 500
budget='budget-P2.csv' if slim else 'budget.csv'
with (root/'hardware'/budget).open(encoding='utf8') as f:
    rows=list(csv.reader(f))[1:]
assert sum(int(r[1]) for r in rows[:-1])==int(rows[-1][1])==expected_budget
print('Allocation verified: CNY',expected_budget,'no quote assumed')
