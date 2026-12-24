# copper shapes with their net, straight from KiCad. usage: nets.py board.kicad_pcb out.json
import sys,json,pcbnew as K
b=K.LoadBoard(sys.argv[1]); K.ZONE_FILLER(b).Fill(b.Zones()); mm=lambda v:round(v/1e6,4); LN={'F.Cu':K.F_Cu,'In1.Cu':K.In1_Cu,'In2.Cu':K.In2_Cu,'B.Cu':K.B_Cu}; en=set(b.GetEnabledLayers().CuStack())
nets=['']; idx={'':0}; pins={}
def nid(n):
    if n not in idx: idx[n]=len(nets); nets.append(n)
    return idx[n]
for p in b.GetPads(): pins.setdefault(p.GetNetname(),[]).append(p.GetParentFootprint().GetReference()+'.'+p.GetNumber())
def polys(ps,n,P):
    ps=K.SHAPE_POLY_SET(ps); ps.Fracture()
    for i in range(ps.OutlineCount()):
        o=ps.Outline(i); P.append([n,[[mm(o.CPoint(k).x),mm(o.CPoint(k).y)] for k in range(o.PointCount())]])
out={}
for l,L in LN.items():
    if L not in en: continue
    S=[];P=[]
    for t in b.GetTracks():
        if not t.IsOnLayer(L): continue
        n=nid(t.GetNetname())
        if t.Type()==K.PCB_VIA_T:
            if t.FlashLayer(L): c=t.GetPosition(); S.append([n,mm(c.x),mm(c.y),mm(c.x),mm(c.y),mm(t.GetWidth(L))])
        elif t.Type()==K.PCB_ARC_T:
            ps=K.SHAPE_POLY_SET(); t.TransformShapeToPolygon(ps,L,0,2000,K.ERROR_INSIDE); polys(ps,n,P)
        else: a,e=t.GetStart(),t.GetEnd(); S.append([n,mm(a.x),mm(a.y),mm(e.x),mm(e.y),mm(t.GetWidth())])
    for p in b.GetPads():
        if not p.IsOnLayer(L) or not p.FlashLayer(L): continue
        n=nid(p.GetNetname()); c=p.GetPosition(); s=p.GetSize(L)
        if p.GetShape(L)==K.PAD_SHAPE_CIRCLE and p.GetOffset(L)==K.VECTOR2I(0,0): S.append([n,mm(c.x),mm(c.y),mm(c.x),mm(c.y),mm(s.x)]); continue
        ps=K.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps,L,0,2000,K.ERROR_INSIDE); polys(ps,n,P)
    for z in list(b.Zones())+[z for f in b.GetFootprints() for z in f.Zones()]:
        if z.GetIsRuleArea() or not z.IsOnLayer(L) or not z.HasFilledPolysForLayer(L): continue
        polys(z.GetFilledPolysList(L),nid(z.GetNetname()),P)
    for d in list(b.GetDrawings())+[d for f in b.GetFootprints() for d in f.GraphicalItems()]:
        if d.IsOnLayer(L) and d.Type() in (K.PCB_SHAPE_T,K.PCB_TEXT_T,K.PCB_FIELD_T):
            if d.Type()==K.PCB_FIELD_T and not d.IsVisible(): continue
            ps=K.SHAPE_POLY_SET(); d.TransformShapeToPolygon(ps,L,0,2000,K.ERROR_INSIDE); polys(ps,nid(d.GetNetname() if d.Type()==K.PCB_SHAPE_T else ''),P)
    out[l]={'S':S,'P':P}
json.dump({'nets':nets,'pins':[len(set(pins.get(n,[]))) if n else 0 for n in nets],'refs':[sorted(set(pins.get(n,[])))[:3] if n else [] for n in nets],'layers':out},open(sys.argv[2],'w'))
print(sys.argv[2],len(nets),{l:(len(v['S']),len(v['P']),sum(1 for s in v['S']+v['P'] if s[0]==0)) for l,v in out.items()})
