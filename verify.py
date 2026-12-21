"""Run from the extracted archive. Standard library only."""
from pathlib import Path
import json,hashlib,math
d=Path(__file__).parent
for line in (d/'SHA256SUMS.txt').read_text('utf8').splitlines():
    sha,n=line.split('  ',1)
    assert hashlib.sha256((d/n).read_bytes()).hexdigest()==sha,n
m=json.loads((d/'measurements.json').read_text('utf8'))
pitches=[]
for key in ['before','after']:
    row=m[key]
    h1,h2=row['holes']
    pitch=math.hypot(h1[1]-h2[1],h1[2]-h2[2])
    assert abs(pitch-(row['board'][1]-sum(row['offsets'])))<0.001
    pitches.append(pitch)
rows=next((d/'02-after').rglob('*.dxf')).read_text('latin1').splitlines()
c={}; circles=[]
for code,value in zip(rows[::2],rows[1::2]):
    k=int(code)
    if k==0:
        if c.get(0)=='CIRCLE' and c.get(8)=='MOUNTING_HOLES':
            circles.append([float(c[10]),float(c[20]),float(c[40])*2])
        c={}
    c[k]=value.strip()
assert sorted(circles)==sorted(r[1:] for r in m['after']['holes'])
assert [round(n,3) for n in pitches]==[143.0,170.0]
print('PASS | file hashes, margins, DXF centres and diameters')
print('H1-H2: %.3f -> %.3f mm, difference %.3f mm' % (*pitches,pitches[1]-pitches[0]))
