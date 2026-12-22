import csv
from pathlib import Path
here = Path(__file__).resolve().parent
with (here.parents[1]/'Test-A-synthetic.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))
assert len(rows)==len({r['fictional_case'] for r in rows})==100
rules = dict(channel='chat',issue='Order status',authenticated='Yes',tracking='Fresh',approval_required='No')
for r in rows:
    assert all(v and v.strip() for k,v in r.items() if k not in ('eligible','reason'))
    assert (r['tracking']=='N/A') == (r['issue']!='Order status')
    blocks = [f'{k}={r[k]}' for k,v in rules.items() if r[k]!=v and r[k]!='N/A']
    r['eligible'] = 'No' if blocks else 'Yes'
    r['route'] = 'human' if blocks else 'simulated_lookup'
    r['reason'] = '; '.join(blocks) or 'Authenticated order status chat; fresh tracking; no approval. Unrecorded safety gates pending.'
    assert (r['route']=='simulated_lookup') == (tuple(r[k] for k in ('issue','channel','tracking','authenticated','approval_required'))==('Order status','chat','Fresh','Yes','No'))
with (here/'replay.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
for name,group in [('all',rows),('lookup',[r for r in rows if r['eligible']=='Yes']),('later screen',[r for r in rows if r['issue'] in ('Returns','Product information') and r['approval_required']=='No'])]:
    print(name,len(group),sum(int(r['agent_minutes_incl_rework']) for r in group))
