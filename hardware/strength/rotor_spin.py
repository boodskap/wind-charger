import gmsh,sys,subprocess,numpy as np,os
step,H,omega,mode,h=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],float(sys.argv[5])
gmsh.initialize();gmsh.option.setNumber("General.Terminal",0)
gmsh.model.occ.importShapes(step);gmsh.model.occ.synchronize()
gmsh.option.setNumber("Mesh.MeshSizeMax",h);gmsh.option.setNumber("Mesh.MeshSizeMin",h/3);gmsh.option.setNumber("Mesh.MeshSizeFromCurvature",14)
gmsh.option.setNumber("Mesh.Algorithm3D",10);gmsh.model.mesh.generate(3);gmsh.model.mesh.setOrder(2)
t,c,_=gmsh.model.mesh.getNodes();X=c.reshape(-1,3);idx={int(a):i+1 for i,a in enumerate(t)}
et,en,ec=gmsh.model.mesh.getElements(3);E=np.array([idx[int(a)] for a in ec[0]]).reshape(-1,10)
E=E[:,[0,1,2,3,4,5,6,7,9,8]]
r=np.hypot(X[:,0],X[:,1])
fix=np.where((r<4.6))[0]+1
top=np.where((X[:,2]>H+.2)&(r>9))[0]+1
o=open('/tmp/fe.inp','w');w=o.write
w('*NODE,NSET=ALL\n');[w(f'{i+1},{a:.5f},{b:.5f},{d:.5f}\n') for i,(a,b,d) in enumerate(X)]
w('*ELEMENT,TYPE=C3D10,ELSET=EA\n');[w(f'{i+1},'+','.join(map(str,e))+'\n') for i,e in enumerate(E)]
def ns(n,s):
  w(f'*NSET,NSET={n}\n');[w(','.join(map(str,s[k:k+12]))+'\n') for k in range(0,len(s),12)]
ns('FIX',fix)
if mode=='pin':ns('TOP',top)
w('*MATERIAL,NAME=A\n*ELASTIC\n1900.,.38\n*DENSITY\n1.07E-9\n*SOLID SECTION,ELSET=EA,MATERIAL=A\n*STEP\n*STATIC\n*BOUNDARY\nFIX,1,3\n')
if mode=='pin':w('TOP,1,2\n')
w(f'*DLOAD\nEA,CENTRIF,{omega**2:.6g},0.,0.,0.,0.,0.,1.\n*NODE PRINT,NSET=ALL,FREQUENCY=0\n*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n');o.close()
subprocess.run('cd /tmp&&OMP_NUM_THREADS=4 ccx -i fe >fe.log',shell=True,check=True)
S={};U={};k=None
for l in open('/tmp/fe.frd'):
  if l.startswith(' -4'):k=l[5:13].strip()
  elif l.startswith(' -1') and k in('STRESS','DISP'):
    n=int(l[3:13]);v=[float(l[13+12*j:25+12*j]) for j in range((len(l.rstrip())-13)//12)]
    (S if k=='STRESS' else U)[n]=v
N=sorted(S);s=np.array([S[n] for n in N]);P=X[np.array(N)-1];rr=np.hypot(P[:,0],P[:,1])
vm=np.sqrt(.5*((s[:,0]-s[:,1])**2+(s[:,1]-s[:,2])**2+(s[:,2]-s[:,0])**2)+3*(s[:,3]**2+s[:,4]**2+s[:,5]**2))
sh=np.hypot(s[:,4],s[:,5]);zz=s[:,2];layer=np.sqrt(np.clip(zz,0,None)**2+3*sh**2)
u=np.array([np.linalg.norm(U[n][:3]) for n in N])
ok=(rr>5)&(P[:,2]<H-1.5)&(P[:,2]>.2)
def rep(n,a,m):
  a=np.where(m,a,0);i=a.argmax();print(f' {n}: max {a[i]:.1f} at {P[i].round(1)}  p99.9 {np.percentile(a[m],99.9):.1f} p99 {np.percentile(a[m],99):.1f}')
print(mode,'nodes',len(X),'umax %.2f mm'%u.max());rep('vonMises',vm,ok);rep('across layers',layer,ok)
for a,b,nm in((0.2,3.8,'disc'),(3.8,6.5,'root'),(6.5,H-3,'mid'),(H-3,H-1.0,'near top')):rep(' layers '+nm,layer,(rr>5)&(P[:,2]>a)&(P[:,2]<b))
