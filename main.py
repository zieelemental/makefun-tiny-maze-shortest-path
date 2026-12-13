import os
g=os.getenv;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(i);l=open(i+'/'+f).read().split();p=1;a=''
while l[p:]:
 R,W=map(int,l[p:p+2]);W+=1;g='#'*W+'#'.join(l[p+2:][:R])+'#'*W;p+=R+2;e=g.index('E');u=v={g.index('S')};d=0
 while v and e not in v:v={x+k for x in v for k in(1,-1,W,-W)if g[x+k]!='#'}-u;u|=v;d+=1
 a+=f'{d*(e in v)or-1}\n'
open(o+'/'+f[:-2]+'out','w').write(a)