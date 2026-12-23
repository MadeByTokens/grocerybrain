"""Seasonal price patterns, from Statistics Canada table 18-10-0245-01 (national averages).

Get the data:  https://www150.statcan.gc.ca/n1/tbl/csv/18100245-eng.zip   (keep it in data/raw/, which git ignores)
Run:           python3 -I research/analysis/seasonality.py data/raw/18100245-eng.zip

Method: each month is compared with the average of the 13 months around it; the median over the years is the usual
seasonal effect. "8/8 yrs" = the effect had the same direction in 8 of 8 years.
"""
import zipfile,csv,io,sys,statistics as st,collections as C
z=zipfile.ZipFile(sys.argv[1]);n=[x for x in z.namelist() if 'Meta' not in x][0]
D=C.defaultdict(dict)
for r in csv.DictReader(io.TextIOWrapper(z.open(n),'utf-8-sig')):
    if r['GEO']=='Canada' and r['VALUE']: D[r['Products'].strip()][r['REF_DATE']]=float(r['VALUE'])
out=[]
for p,s in D.items():
    k=sorted(s)
    if len(k)<118: continue
    dev=C.defaultdict(list)            # price vs centred 13-month mean
    for i in range(6,len(k)-6): dev[int(k[i][5:])].append(s[k[i]]/st.mean(s[x] for x in k[i-6:i+7])-1)
    m={a:st.median(b) for a,b in dev.items()}
    lo,hi=min(m,key=m.get),max(m,key=m.get)
    out.append((m[hi]-m[lo],p,lo,m[lo],sum(x<0 for x in dev[lo]),len(dev[lo]),hi,m[hi],sum(x>0 for x in dev[hi]),len(dev[hi])))
out.sort(reverse=True)
print('foods',len(out),'swing>=15%:',sum(o[0]>=.15 for o in out),' <5%:',sum(o[0]<.05 for o in out))
for o in out[:16]: print(f"{o[1]:34s} swing {o[0]:.0%} low m{o[2]} {o[3]:+.0%} ({o[4]}/{o[5]} yrs) high m{o[6]} {o[7]:+.0%} ({o[8]}/{o[9]})")
print('--- change Oct 2025 -> Oct 2026');c=sorted(((s['2026-10']/s['2025-10']-1,p) for p,s in D.items() if '2025-10' in s and '2026-10' in s),reverse=True)
print([f"{p} {v:+.0%}" for v,p in c[:7]],[f"{p} {v:+.0%}" for v,p in c[-5:]])
