import csv
from pathlib import Path
root=Path(__file__).resolve().parent
def read(file):
 with (root/file).open(newline='') as f:return list(csv.DictReader(f))
raw=read('../Test-A-synthetic.csv');assert len(raw)==len({x['fictional_case'] for x in raw})==100
eligible={x['fictional_case'] for x in raw if (x['channel'],x['issue'],x['authenticated'],x['tracking'],x['approval_required'])==('chat','Order status','Yes','Fresh','No')}
for path in ['T1/audit.csv','T2a/replay.csv']:
 rows=read(path);assert len(rows)==100
 for x,y in zip(raw,rows):
  assert all(y[k]==v for k,v in x.items() if k not in ('eligible','reason'))
  assert y['reason'] and y['eligible']==('Yes' if x['fictional_case'] in eligible else 'No')
  if 'route' in y:assert y['route']==('simulated_lookup' if y['eligible']=='Yes' else 'human')
print('100 matched rows; eligible cases:',len(eligible))
for x in read('T3/scenarios.csv'):
 v,o=float(x['vendor_hours_cut']),float(x['ot_hours_cut']);assert v%25==0 and 0<=v<=500 and 0<=o<=80
 net=v*20+o*25-float(x['new_usd_mo']);assert abs(net-float(x['net_cut_usd_mo']))<.01 and abs(20000-net-float(x['spend_usd_mo']))<.01
print('Cost and contract checks passed')
