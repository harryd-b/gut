// One nonlinear loop, RK4 in canonical variables.
'use strict'
const {F,L,T,B,p,x,n,g,M,end,steps}=JSON.parse(require('node:fs').readFileSync(0,'utf8'))
const N=F.length,H=N*4,dt=1/(steps*n),beta=g?1/g:0
const vec=(len=N)=>new Float64Array(len)
const y=vec(H),tmp=vec(H),d=vec(H),sum=vec(H)
const nu=vec(),stress=vec(),edge=vec(),grad=vec()
y.set(F);y.set(p,N);y.set(L,2*N)
const left=i=>i===0?N-1:i-1,right=i=>i===N-1?0:i+1
function rhs(z){
  for(let i=0;i<N;i++)nu[i]=Math.exp(z[2*N+i])
  for(let i=0;i<N;i++){
    const j=right(i),r=grad[i]=n*(z[j]-z[i]+(j===0?2*Math.PI:0))
    stress[i]=.5*(nu[i]+nu[j])*r;edge[i]=.25*r*r
  }
  for(let i=0;i<N;i++){
    const j=left(i),m=nu[i],r=z[N+i],a=i+2*N
    d[i]=m*r
    d[i+N]=n*(stress[i]-stress[j])-m*Math.sin(z[i])
    d[a]=z[a+N]
    d[a+N]=n*n*(z[2*N+j]+z[2*N+right(i)]-2*z[a])-.36*z[a]-
             g*m*(1-Math.cos(z[i])+.5*r*r+edge[i]+edge[j])
  }
}
function sample(t){
  let Q=0,P=0,E=0,W=0,R=0,C=0,S=0,J=0,X=NaN,count=0,V=0,wave=0
  for(let i=0;i<N;i++){
    const j=left(i),k=right(i),f=y[i],r=y[N+i],l=y[2*N+i],w=y[3*N+i]
    const fx=(-grad[left(j)]+7*grad[j]+7*grad[i]-grad[k])/12
    const lx=n*(y[2*N+left(j)]-8*y[2*N+j]+8*y[2*N+k]-y[2*N+right(k)])/12
    const e=nu[i]*(.5*r*r+1-Math.cos(f)+edge[i]+edge[j])+
        beta*(.5*(w*w+.36*l*l)+.25*n*n*((y[2*N+k]-l)**2+(l-y[2*N+j])**2))
    E+=e;C+=e*Math.cos(Math.PI*x[i]/16);S+=e*Math.sin(Math.PI*x[i]/16)
    P-=r*fx+beta*w*lx
    J-=nu[i]*nu[i]*r*fx+beta*w*lx
    Q-=(f-F[i])*T[i]*Math.exp(-L[i])+beta*(l-L[i])*B[i]
    V-=d[i]*T[i]*Math.exp(-L[i])+beta*w*B[i]
    const weight=(1-Math.cos(f))*fx*Math.min(1,Math.max(0,6-Math.abs(x[i])))
    R+=weight;W+=weight*x[i]
    if(i<N-1 && f<Math.PI && y[k]>=Math.PI){X=x[i]+(Math.PI-f)/grad[i];count++}
    wave+=r*Math.sin(Math.PI*x[i]/16)
  }
  const row=[t,Q/(n*M),V/(n*M),X,W/R,16*Math.atan2(S,C)/Math.PI,
    Math.hypot(C,S)/E,P/n,E/n,J/E,nu[N/2],wave/n]
  if(count!==1||!row.every(Number.isFinite))throw Error('invalid crossing or state')
  process.stdout.write(row.join(',')+'\n')
}
for(let m=0;m<=end*n*steps;m++){
  rhs(y)
  if(m%(n*steps/8)===0)sample(m*dt)
  if(m===end*n*steps)break
  sum.set(d)
  for(let s=1;s<=3;s++){
    const h=s===3?dt:dt/2
    for(let i=0;i<H;i++)tmp[i]=y[i]+h*d[i]
    rhs(tmp)
    for(let i=0;i<H;i++)sum[i]+=(s===3?1:2)*d[i]
  }
  for(let i=0;i<H;i++)y[i]+=dt*sum[i]/6
}
