// Polar areal evolution. Run from repo root after phase285seed.py.
'use strict'
const fs=require('node:fs')
const scan=Number(process.argv[8])||0, share=scan?scan/100:.25
const ring=['pulseZ','pulseF'].includes(process.argv[7])
const farField=process.argv[7]==='farField'
const pump=process.argv[7]==='pump'
const dense=process.argv[7]==='dense'||pump
const clock=process.argv[7]==='clock'||dense
const cycle=process.argv[7]==='cycle'||farField||clock
const dir=pump?'data/phase293/':dense?'data/phase292/':clock?'data/phase291/':farField?'data/phase290/':cycle?'data/phase289/':ring?'data/phase288/':scan?'data/phase286/':'data/phase285/'
const [n,eps,end,raw=0,steps=2]=process.argv.slice(2).map(Number)
const kind=process.argv[7]||''
const alt=process.argv[8]==='alt'
const seedPath=ring?dir+'seed'+n+'_'+scan+'.json':scan && scan!==25 ? dir+'seed'+n+'_'+scan+'.json':'data/phase285/seed'+n+kind+'.json'
const initial=JSON.parse(fs.readFileSync(seedPath))
const [ef,ez,F,Z,fa,za,grid]=cycle?[null,null,initial.F,initial.Z,initial.F,initial.Z,initial.grid]:initial
const [phase,fast,offset]=process.argv.slice(9).map(Number)
const L=grid.length, len=L+2, tot=4*len, dt=1/(steps*n), k=.19,w=1-share,pi=Math.PI
const vec=()=>new Float64Array(len), state=()=>new Float64Array(tot)
const r=vec(),J=vec(),Jx=vec(),a=vec(),X=vec(),T=vec(),U=vec(),S=vec(),Q=vec()
const fx=vec(),zx=vec(),A=vec(),N=vec(),b=vec()
const Y=state(),tmp=state(),d=state(),sum=state(),bias=state()
let probe=1,core=1,minN,imin
for(let i=1;i<=L;i++){
  const x=grid[i-1]
  r[i]=x+6*(x-Math.atan(x))
  J[i]=1+6*x*x/(1+x*x)
  Jx[i]=12*x/(1+x*x)**2
  if(kind==='zoom'){
    const t=Math.tanh((x-.36)/.044),D=1+.35/.044*(1-t*t)
    Jx[i]=Jx[i]/D**2+J[i]*2*t*(D-1)/(.044*D**3)
    J[i]/=D
  }
  Y[i]=F[i-1];Y[len+i]=Z[i-1]
  if(r[i]<=4)probe=i
  if(r[i]<=.3387)core=i
}
Y[L+1]=2*Y[L]-Y[L-1]
Y[len+L+1]=2*Y[len+L]-Y[len+L-1]
// Integrate cubic interpolants interval by interval, with one-sided ends.
function prefix(v,origin){
  let left=origin,mid=v[1],right=v[2]
  let acc=(9*origin+19*mid-5*right+v[3])/(24*n)
  v[1]=acc
  for(let i=2;i<L;i++){
    const next=v[i+1]
    acc+=(-left+13*(mid+right)-next)/(24*n)
    v[i]=acc
    left=mid;mid=right;right=next
  }
  v[L]=acc+(5*right+8*mid-left)/(12*n)
}
// Integrate from the regular centre, including the first odd node.
function integrate(v){
  const first=(19*v[1]-5*v[2]+v[3])/(24*n)
  let prev=0,last=first,old=v[1],before=0
  v[1]=first
  for(let i=2;i<=L;i++){
    const next=prev+(old*4+v[i]+before)/(3*n)
    before=old
    old=v[i];v[i]=next;prev=last;last=next
  }
}
function rhs(y,out){
  for(let i=1;i<=L;i++){
    const R=r[i],rr=R*R,f=y[i],z=y[len+i],p=y[2*len+i],v=y[3*len+i]
    const sf=Math.sin(f),sn=Math.sin(2*f),q=(-f+sn/2)/pi
    const g=fx[i]=i===L?0:n*((i===1? -f:y[i-2])-8*y[i-1]+8*y[i+1]-y[i+2])/(12*J[i])
    const j=len+i
    const h=zx[i]=i===L?0:n*((i===1? -z:y[j-2])-8*y[j-1]+8*y[j+1]-y[j+2])/(12*J[i])
    Q[i]=q
    T[i]=rr*(g*g+p*p+w*((h+2*z/R)**2+v*v))
    U[i]=2*sf*sf+(share*q*q+w*(q+rr*z)**2)/rr
    S[i]=sn-2*sf*sf/pi*(q/rr+w*z)
    a[i]=k*T[i]*J[i]/R
  }
  if(alt)prefix(a,0);else integrate(a)
  for(let i=1;i<=L;i++){
    A[i]=Math.exp(a[i]-a[L])
    X[i]=A[i]*(alt?1-k*U[i]:T[i]+U[i])*J[i]
  }
  if(alt){
    prefix(X,Math.exp(-a[L])/(1+.35/.044*(1-Math.tanh(.36/.044)**2)))
    for(let i=1;i<=L;i++)X[i]=(r[i]*A[i]-X[i])/k
  }else integrate(X)
  minN=1
  for(let i=1;i<L;i++){
    const R=r[i],rr=R*R,C=k*X[i]/(R*A[i])
    const B=b[i]=A[i]*(N[i]=1-C),br=A[i]*(C-k*U[i])/R
    if(N[i]<minN){minN=N[i];imin=i}
    const f=y[i],j=i+len,z=y[j],h=J[i]
    const frr=(n*n*(-(i===1?-f:y[i-2])+16*y[i-1]-30*f+16*y[i+1]-y[i+2])/12-fx[i]*Jx[i])/(h*h)
    const zrr=(n*n*(-(i===1?-z:y[j-2])+16*y[j-1]-30*z+16*y[j+1]-y[j+2])/12-zx[i]*Jx[i])/(h*h)
    out[i]=B*y[i+2*len];out[j]=B*y[j+2*len]
    out[i+2*len]=B*(frr+2*fx[i]/R)+br*fx[i]-A[i]*S[i]/rr-bias[i+2*len]
    out[j+2*len]=B*(zrr+2*zx[i]/R-2*z/rr)+br*(zx[i]+2*z/R)-A[i]*(Q[i]/rr+z)-bias[j+2*len]
  }
}
if(!raw){rhs(Y,d);bias.set(d)}
const equilibriumMass=X[L]
for(let i=1;i<L-1;i++){
  if(clock){
    const state=initial.modes[phase]
    for(let j=0;j<4;j++)if(!fast||j%2)Y[j*len+i]+=eps*state[j][i-1]
  }else if(cycle){
    for(const [mode,amp,angle] of [[initial.low,eps,phase*pi/4],[initial.high,fast,offset*pi/4]]){
      for(let j=0;j<4;j++)Y[j*len+i]+=amp*(mode.real[j][i-1]*Math.cos(angle)-mode.imag[j][i-1]*Math.sin(angle))
    }
  }else if(ring)Y[(kind==='pulseZ'?len:0)+i]+=eps*ef[i-1]
  else {Y[i]+=eps*ef[i-1];Y[len+i]+=eps*ez[i-1]}
}
const file=dir+[n,eps,raw,steps].join('_')+kind+(alt?'alt':'')+(scan||'')+'.csv'
const taps=scan?(farField?[.5,2,16,32,64]:cycle?[.5,1,2,4,8,16]:ring?[.5,1,2,4,8]:[2,4,8,16,32]).map(R=>r.findIndex(x=>x>R)-1):[]
const samples=[]
const clockTaps=clock?initial.indices:[]
let csv='t,center,minN,rmin,half,coreF,dA,dB,mass,m4,flux,degree,q4,probe\n'
if(alt)csv=csv.trim()+',maxDeltaC\n'
if(ring)csv=csv.trim()+',F05,Z05,F1,Z1,F2,Z2,F4,Z4,F8,Z8\n'
function record(t){
  if(clock){
    samples.push(t,X[L],minN,Math.exp(-a[L]))
    for(const j of clockTaps)samples.push(A[j]*Math.sqrt(N[j]),b[j],Y[j]-F[j-1],Y[len+j]-Z[j-1])
    return
  }
  if(farField){
    samples.push(t,X[L],X[L]-equilibriumMass,minN,Y[taps[0]]-F[taps[0]-1],Y[len+taps[1]]-Z[taps[1]-1])
    for(const j of taps.slice(2)){
      const c=-2*N[j]*r[j]**2
      samples.push(X[j]/A[j],b[j]*Y[2*len+j],c*fx[j],b[j]*Y[3*len+j],c*w*(zx[j]+2*Y[len+j]/r[j]))
    }
    return
  }
  if(cycle){
    samples.push(t,X[L]+share/r[L],minN,Math.exp(-a[L]),Y[core]-F[core-1])
    for(const j of taps){
      const c=-2*N[j]*r[j]**2
      samples.push(Y[j]-F[j-1],Y[len+j]-Z[j-1])
      if(r[j]>6)samples.push(b[j]*Y[2*len+j],c*fx[j],b[j]*Y[3*len+j],c*w*(zx[j]+2*Y[len+j]/r[j]))
    }
    return
  }
  let da=0,db=0,half=NaN
  for(let i=1;i<=probe;i++){
    const f=Y[i],z=Y[i+len]
    if(f<=-pi/2 && Y[i-1]>-pi/2)
      half=r[i-1]+(r[i]-r[i-1])*(-pi/2-Y[i-1])/(f-Y[i-1])
    da+=J[i]*r[i]**2*((f-fa[i-1])**2+w*(z-za[i-1])**2)/n
    db+=J[i]*r[i]**2*((f-F[i-1])**2+w*(z-Z[i-1])**2)/n
  }
  const i=probe
  const flux=-2*b[i]*N[i]*r[i]**2*(fx[i]*Y[i+2*len]+w*(zx[i]+2*Y[i+len]/r[i])*Y[i+3*len])
  const row=[t,Math.exp(-a[L]),minN,r[imin],half,Y[core]-F[core-1],Math.sqrt(da),Math.sqrt(db),
    X[L]+share/r[L],X[i]/A[i],flux,Q[L],Q[i],r[i]]
  for(const j of taps){
    if(ring){row.push(Y[j]-F[j-1],Y[len+j]-Z[j-1]);continue}
    // Each signed flux is the product of a time derivative and its conjugate stress.
    const c=-2*N[j]*r[j]**2
    samples.push(r[j],X[j]/A[j],b[j]*Y[2*len+j],c*fx[j],
                 b[j]*Y[3*len+j],c*w*(zx[j]+2*Y[len+j]/r[j]))
  }
  if(alt){
    const check=vec()
    for(let j=1;j<=L;j++)check[j]=A[j]*(T[j]+U[j])*J[j]
    prefix(check,0)
    let err=0
    for(let j=1;j<L;j++)err=Math.max(err,k*Math.abs(check[j]-X[j])/(r[j]*A[j]))
    row.push(err)
  }
  csv+=row.join(',')+'\n'
}
for(let m=0;m<=end*n*steps;m++){
  rhs(Y,d)
  if(!Number.isFinite(minN+A[1]+X[L]))throw Error('nonfinite at '+m*dt)
  if(m%(n*steps/(cycle&&!dense?5:20))===0 || minN<.01)record(m*dt)
  if(minN<.01 || m===end*n*steps)break
  sum.set(d)
  for(let s=1;s<=3;s++){
    const h=s===3?dt:dt/2
    for(let i=0;i<tot;i++)tmp[i]=Y[i]+h*d[i]
    rhs(tmp,d)
    for(let i=0;i<tot;i++)sum[i]+=(s===3?1:2)*d[i]
  }
  for(let i=0;i<tot;i++)Y[i]+=dt/6*sum[i]
}
if(cycle){
  const name=dir+[n,scan,eps,phase,fast,offset].join('_')+'.f64.gz'
  fs.writeFileSync(name,require('node:zlib').gzipSync(Buffer.from(Float64Array.from(samples).buffer)))
  console.log(name,minN)
  process.exit(0)
}
fs.writeFileSync(file,csv)
if(scan&&!ring)fs.writeFileSync(file.replace('.csv','.f64.gz'),require('node:zlib').gzipSync(Buffer.from(Float64Array.from(samples).buffer)))
console.log(file,csv.trim().split('\n').at(-1))
