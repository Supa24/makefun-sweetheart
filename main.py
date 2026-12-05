import json,os,re
# Tiny warm companion: name + first word of the mood list + every name of
# each user line the message brings up (shared 3+ letter word); nothing else
# capitalised, so no unasked name can leak in; remember holds the message's names.
M={'happy':['yay','wonderful','delighted','celebrate','glad','sunshine'],'sad':['sorry','hug','comfort','gentle','tissues','heart'],'tired':['rest','nap','cozy','recharge','cheer','pillow'],'anxious':['breathe','steady','safe','calm','slowly','grounded'],'angry':['vent','unfair','fuming','rant','frustrating','steam'],'excited':['thrilling','buzzing','woohoo','eager','ecstatic','hype'],'lonely':['company','together','friend','beside','alone','visit'],'bored':['game','puzzle','adventure','explore','riddle','quest']}
def W(s):return re.findall(r'[^\W_]+',s)
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for f in sorted(os.listdir(I)):
 if f.endswith('.in'):
  d=json.load(open(os.path.join(I,f)))
  m=d['message'];h=d['history'];n=d['name']
  U=[x[6:]for x in h if x[:6]=='user: '];C=[x[11:]for x in h if x[:11]=='companion: ']
  mw={w.lower()for w in W(m)if len(w)>2}
  B=[u for u in U if any(len(w)>2 and w.lower()in mw for w in W(u))]
  R=[]
  for u in B:
   for w in N(u):
    if w not in R:R.append(w)
  t='I remember '+', '.join(R)+'.'if R else'tell me more.'
  r=n+', '+M[d['mood']][0]+'. '+t
  while len(r)>400 and R:R.pop();r=n+', '+M[d['mood']][0]+'. I remember '+', '.join(R)+'.'
  if C and[w.lower()for w in W(r)]==[w.lower()for w in W(C[-1])]:r+=' always'
  q=[]
  for w in N(m):
   if w not in q:q.append(w)
  e='';s=[]
  for w in q:
   if e and len(e)+1+len(w)>100:s.append(e);e=w
   else:e=e+' '+w if e else w
  if e:s.append(e)
  os.makedirs(O,exist_ok=True)
  open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':r,'remember':s[:10]},ensure_ascii=False)+'\n')
