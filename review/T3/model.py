import csv
from pathlib import Path
out = Path(__file__).resolve().parent
with (out.parents[1]/'Test-A-synthetic.csv').open() as f:
    cases = list(csv.DictReader(f))
def eligible(r):
    return (r['channel'],r['issue'],r['authenticated'],r['tracking'],r['approval_required']) == ('chat','Order status','Yes','Fresh','No')
def minutes(rows):
    return sum(int(r['agent_minutes_incl_rework']) for r in rows)
pilot = list(filter(eligible,cases))
h = {s: minutes(r for r in pilot if r['shift']==s)*38000/minutes(cases)/60 for s in ('Vendor','Overtime','Core')}
assert (len(pilot),minutes(pilot),minutes(cases)) == (14,77,951)
with (out/'scenarios.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('hypothesis,vendor_hours_cut,ot_hours_cut,gross_cut_usd_mo,new_usd_mo,net_cut_usd_mo,spend_usd_mo,above_target_usd_mo,setup_usd,simple_payback_months'.split(','))
    def row(name,v,o,launch=True):
        assert 0<=v<=500 and v%25==0 and 0<=o<=80
        gross=v*20+o*25
        fees=1000 if launch else 0
        net=gross-fees
        w.writerow([name,int(v),round(o,4),round(gross,2),fees,round(net,2),round(20000-net,2),round(10000-net,2),5000 if launch else 0,round(5000/net,2) if net>0 else 'NA'])
    row('Baseline',0,0,False)
    row('Launch without cancellable shifts',0,0)
    for fraction in (.5,1):
        row(f'Pilot shift tags at {fraction:.0%} time removal and full matching',25*int(h['Vendor']*fraction/25),h['Overtime']*fraction)
    row('Pilot perfect pooling highest rate first',0,sum(h.values()))
    row('Recurring break-even example',50,0)
    for v in (450,475,500):
        row('Target boundary only',v,(11000-v*20)/25)
    row('Entire variable bill eliminated',500,80)
