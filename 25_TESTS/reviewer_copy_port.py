# reviewer_copy_port.py -- put an agreed document into a reviewer's commented copy as tracked changes (2026-12-21).
#
# Built for Karl's round on Valuing Draft Picks (Thomas: "Changes only"). Starts from the reviewer's file, so his comments and
# his own tracked edits stay where he put them; each paragraph whose accept-all text differs from the agreed text is rebuilt
# character by character, keeping every comment anchor and the reviewer's insertions and deletions at their places; the
# differences go in as tracked insertions and deletions by AUTHOR (a reviewer's inserted text the agreed text drops is a
# deletion nested in his insertion); new paragraphs go in as tracked insertions; Figures 1 and 3 are copied from the agreed
# file (a tracked change cannot carry an image). Run: python -I reviewer_copy_port.py REVIEWER.docx OUT.docx AGREED.txt AGREED.docx
# (AGREED.txt: one line per paragraph, the accept-all text). Checks used: accept all = the agreed text; reject the author's
# changes = the reviewer's file; the same words under every comment anchor; the Word validator.

# Port the agreed text into Karl's commented copy as tracked changes by AUTHOR, keeping Karl's comments and tracked edits.
import zipfile, sys, re, copy, difflib, datetime, shutil
from lxml import etree
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'; w=lambda t:'{%s}%s'%(W,t)
XS='{http://www.w3.org/XML/1998/namespace}space'
SRC,OUT,FINAL,AUTHOR=sys.argv[1],sys.argv[2],sys.argv[3],'Thomas Mihaljevic'
NOW=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z')
z=zipfile.ZipFile(SRC); files={i.filename:z.read(i.filename) for i in z.infolist()}; z.close()
d=etree.fromstring(files['word/document.xml'])
NID=[max([int(e.get(w('id'))) for e in d.iter() if (e.get(w('id')) or '').isdigit()]+[0])+10000]
def nid():
    NID[0]+=1; return str(NID[0])
def mark(tag,author=AUTHOR,date=NOW,src=None):
    e=etree.Element(w(tag)); e.set(w('id'),nid())
    e.set(w('author'),src.get(w('author')) if src is not None else author); e.set(w('date'),src.get(w('date')) if src is not None else date)
    return e
def view(p): return ''.join(t.text or '' for t in p.iter(w('t')) if w('del') not in [a.tag for a in t.iterancestors()])

def rebuild(p,target):
    # atoms: chars of the accept-Karl view with (rPr, karl_ins element or None); markers at char offsets
    chars=[]; markers={}
    def add_marker(el): markers.setdefault(len(chars),[]).append(el)
    def take_run(r,kins):
        kids=[c for c in r if c.tag not in (w('rPr'),w('lastRenderedPageBreak'))]
        if not kids or any(c.tag!=w('t') for c in kids):
            assert not any(c.tag==w('t') for c in kids), 'run mixes text and other content'
            add_marker(copy.deepcopy(r) if kins is None else wrap_kins(r,kins)); return
        rpr=r.find(w('rPr'))
        for t in kids:
            for ch in (t.text or ''): chars.append((ch,rpr,kins))
    def wrap_kins(r,kins):
        e=mark('ins',src=kins); e.append(copy.deepcopy(r)); return e
    for c in list(p):
        if c.tag==w('pPr'): continue
        if c.tag==w('r'): take_run(c,None)
        elif c.tag==w('ins'):
            for r in c:
                assert r.tag==w('r'); take_run(r,c)
        else: add_marker(copy.deepcopy(c))      # comment ranges, Karl's deletions, bookmarks, proofErr
        p.remove(c)
    A=''.join(ch for ch,_,_ in chars); assert A==view_orig[id(p)], 'view mismatch'
    tok=lambda s: re.findall(r'\s+|[^\s]+',s)
    ta,tb=tok(A),tok(target)
    oa=[0]; [oa.append(oa[-1]+len(x)) for x in ta]
    items=[]   # (kind, char/text or marker, rpr, kins)
    def emit_markers(k):
        for m in markers.pop(k,[]): items.append(('mark',m,None,None))
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,ta,tb,autojunk=False).get_opcodes():
        a1,a2=oa[i1],oa[i2]
        for k in range(a1,a2):
            emit_markers(k); ch,rpr,kins=chars[k]
            items.append(('keep' if op=='equal' else 'del',ch,rpr,kins))
        if op in ('insert','replace'):
            if op=='insert': emit_markers(a1) if False else None
            ref=chars[a2-1] if a2>0 else (chars[0] if chars else (None,None,None))
            items.append(('ins',''.join(tb[j1:j2]),ref[1],None))
    for k in sorted(markers): 
        for m in markers[k]: items.append(('mark',m,None,None))
    # group into runs
    def rkey(it): return (it[0], etree.tostring(it[2]) if it[2] is not None else b'', id(it[3]) if it[3] is not None else 0)
    groups=[]
    for it in items:
        if it[0]=='mark': groups.append([it]); continue
        if groups and groups[-1][0][0]!='mark' and rkey(groups[-1][0])==rkey(it): groups[-1].append(it)
        else: groups.append([it])
    for g in groups:
        kind=g[0][0]
        if kind=='mark': p.append(g[0][1]); continue
        text=''.join(x[1] for x in g); rpr,kins=g[0][2],g[0][3]
        r=etree.Element(w('r'))
        if rpr is not None: r.append(copy.deepcopy(rpr))
        t=etree.SubElement(r,w('delText' if kind=='del' else 't')); t.text=text; t.set(XS,'preserve')
        el=r
        if kind=='del': dl=mark('del'); dl.append(r); el=dl
        if kind=='ins': ins=mark('ins'); ins.append(r); el=ins
        if kins is not None: k=mark('ins',src=kins); k.append(el); el=k
        p.append(el)

def insert_after(p,text):
    q=etree.Element(w('p')); ppr=copy.deepcopy(p.find(w('pPr'))) if p.find(w('pPr')) is not None else etree.Element(w('pPr'))
    for x in ppr.findall(w('rPr')): ppr.remove(x)
    rp=etree.SubElement(ppr,w('rPr')); rp.append(mark('ins')); q.append(ppr)
    r0=next((r for r in p.iter(w('r')) if r.find(w('t')) is not None),None)
    ins=mark('ins'); r=etree.SubElement(ins,w('r'))
    if r0 is not None and r0.find(w('rPr')) is not None: r.append(copy.deepcopy(r0.find(w('rPr'))))
    t=etree.SubElement(r,w('t')); t.text=text; t.set(XS,'preserve'); q.append(ins); p.addnext(q); return q

P=list(d.iter(w('p'))); view_orig={id(p):view(p) for p in P}
A=[view(p) for p in P]; F=open(FINAL,encoding='utf-8').read().split('\n')
inserts=[]
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,F,autojunk=False).get_opcodes():
    if op=='equal': continue
    if op=='replace':
        n=min(i2-i1,j2-j1)
        for k in range(n): rebuild(P[i1+k],F[j1+k])
        assert i2-i1<=j2-j1, 'paragraphs removed'
        for k in range(n,j2-j1): inserts.append((P[i2-1],F[j1+k]))
    elif op=='insert': inserts.append((P[i1-1],*F[j1:j2]))
    else: raise SystemExit(f'unhandled {op}')
for ins in inserts:
    anchor=ins[0]
    for text in ins[1:]: anchor=insert_after(anchor,text)
files['word/document.xml']=etree.tostring(d,xml_declaration=True,encoding='UTF-8',standalone=True)
# the redrawn figures (Figure 1 and Figure 3), which a tracked change cannot carry
if len(sys.argv)>4:
    zf=zipfile.ZipFile(sys.argv[4])
    for m in ('word/media/image1.png','word/media/image3.png'): files[m]=zf.read(m)
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED) as o:
    for k,v in files.items(): o.writestr(k,v)
print('rebuilt paragraphs and', sum(len(x)-1 for x in inserts),'inserted')
