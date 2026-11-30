import json as j,os,re,difflib
F=lambda s:re.findall('[a-z0-9]+',s.lower())
n=os.listdir('/input')[0]
d=j.load(open('/input/'+n));r=d['request'];u=r['user'];E=d['events'];o=[]
q=[t for t in F(r['query'])if t[1:]and t not in'and for in is not on the to'.split()]if(m:=r['budget'].get('maxBeliefs'))is None or m>2 else[]
A={*r['scope']}-{'user:universal'};R=[]
for i,e in enumerate(E):
 a=e['attributes'];g=a.get
 if all([e['role']=='fact',e['owner']==u,not(g('pinned')or g('superseded_by')or g('resolved_at')),(g('type')or'')[:1]!='o',(g('scope')or' ')[0]in A]):
  C={*a['canonical_name'].split('_')};L=[*map(F,a['aliases'])];N=C.union(*L);v=any(set(l)<=set(q)for l in L);s=z=0;f=v
  for x in q:
   if x in N:s+=2;f|=x in C
   elif x[2:]and difflib.get_close_matches(x,N,1,.85):s+=1.4;z=max(z,len(x))
  if s:R.append((-s,i,e['id'],f or z>5))
if R:
 R.sort()
 if R[0][3]:o=[x[2]for x in R[:10]]
elif 'city' in q:
 b=-1
 for e in E:
  if e['role']=='user'and e['owner']==u:
   c=len(re.findall(r'(?:^|\s)[A-Z]',e.get('content')or''))
   if c>b:b=c;o=[e['id']]
os.makedirs('/output',511,1);j.dump(o,open('/output/'+n[:-2]+'out','w'))
