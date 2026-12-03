import sys,glob,json,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
a=sys.argv[1:]
f=a[0]if a else glob.glob('/input/*.in')[0]
o=a[1]if len(a)>1 else '/output/'+f[f.rfind('/')+1:-3]+'.out'
c=json.load(open(f,encoding='utf-8'))
n,m,h,g=c['name'],c['mood'],c['history'],c['message']
q={w.lower()for w in W(g)if len(w)>2}
r=[]
for t in h:
 if t[:6]=='user: 'and any(len(w)>2 and w.lower()in q for w in W(t[6:])):
  for x in N(t[6:]):
   if x not in r:r.append(x)
s='%s, %s, I am here for you all day'%(n,M[m])
if r:s+=', thinking of '+' and '.join(r)
s+='.'
l=[t[11:]for t in h if t[:11]=='companion: ']
if l and[w.lower()for w in W(s)]==[w.lower()for w in W(l[-1])]:s+=' always'
b=[]
for x in N(g):
 if x not in b:b.append(x)
y=[];v=''
for x in b:
 z=('met 'if not v else v+' ')+x
 if len(z)>100:y.append(v);v='met '+x
 else:v=z
if v:y.append(v)
w=open(o,'w');w.write(json.dumps({'reply':s,'remember':y})+'\n');w.close()
