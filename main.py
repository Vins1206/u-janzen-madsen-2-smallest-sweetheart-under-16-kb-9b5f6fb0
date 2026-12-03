import sys,os,json,re
M={'happy':'yay','sad':'hug','tired':'rest','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
a=sys.argv
if len(a)>2:i,o=a[1],a[2]
elif len(a)>1:i,o=a[1],None
else:
 d=[f for f in os.listdir('/input') if f.endswith('.in')];i='/input/'+d[0];o='/output/'+d[0][:-3]+'.out'
c=json.load(open(i,encoding='utf-8'))
m=c['message'];mw={w.lower() for w in W(m) if len(w)>2}
u=[h[6:] for h in c['history'] if h.startswith('user: ')]
r=[]
for l in u:
 if any(len(w)>2 and w.lower() in mw for w in W(l)):
  for n in N(l):
   if n not in r:r.append(n)
p=f"Oh {c['name']}, {M[c['mood']]}!"
if r:p+=f" I remember {' '.join(r)}."
v=[h[11:] for h in c['history'] if h.startswith('companion: ')]
if v:
 L=[w.lower() for w in W(v[-1])]
 while [w.lower() for w in W(p)]==L:p+=' again'
s=json.dumps({'reply':p,'remember':[' '.join(N(m))] if N(m) else []},ensure_ascii=False)
if o:
 d=os.path.dirname(o)
 if d:os.makedirs(d,exist_ok=True)
 open(o,'w',encoding='utf-8').write(s+'\n')
else:print(s)
