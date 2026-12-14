from glob import*
f=glob('/input/*')[0]
a=open(f).read().split()[::-1];r=''
for _ in[0]*int(a.pop()):
 R=int(a.pop());w=int(a.pop())+1;m='#'*w+'#'.join(a.pop()for _ in[0]*R)+'#'*w
 q={m.find('S')};v=q;t=m.find('E');d=0
 while q and t not in q:
  q={y for x in q for y in(x+1,x-1,x+w,x-w)if m[y]!='#'}-v;v|=q;d+=1
 r+=str(d if q else-1)+'\n'
open('/output/'+f[7:-2]+'out','w').write(r)
