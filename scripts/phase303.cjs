// Coupled RK4 stages. State blocks 0,1 are first and second variations.
// Remaining blocks are independent nonlinear targets.
'use strict'
const fs=require('node:fs')
const {F,L,T,B,profile,n,g,M,end,amps,reverse}=JSON.parse(fs.readFileSync(0,'utf8'))
const N=F.length,S=N*4,size=S*(amps.length+2),dt=(reverse?-1:1)/(4*n)
const vec=(len=N)=>new Float64Array(len)
const y=vec(size),d=vec(size),tmp=vec(size),sum=vec(size)
const nu=L.map(Math.exp),sn=F.map(Math.sin),cs=F.map(Math.cos)
const grad=vec(),ee=vec(),dn=vec(),d2n=vec(),flux=vec(),de=vec(),de2=vec()
const right=i=>i+1===N?0:i+1,left=i=>i===0?N-1:i-1
for(let i=0;i<N;i++){
  grad[i]=n*(F[right(i)]-F[i]+(i===N-1?2*Math.PI:0))
  y[N+i]=profile[i]
  for(let a=0;a<amps.length;a++){
    const o=(2+a)*S+i
    y[o]=F[i];y[o+N]=amps[a]*profile[i];y[o+2*N]=L[i]
  }
}
for(let i=0;i<N;i++)ee[i]=1-cs[i]+.25*(grad[i]**2+grad[left(i)]**2)
function rhs(z){
  for(let i=0;i<N;i++){
    const v=z[2*N+i],p=z[N+i]
    dn[i]=nu[i]*v
    d2n[i]=nu[i]*(z[S+2*N+i]+.5*v*v)
    d[i]=nu[i]*p
    d[S+i]=nu[i]*z[S+N+i]+dn[i]*p
  }
  for(let i=0;i<N;i++){
    const j=right(i),du=n*(z[j]-z[i]),du2=n*(z[S+j]-z[S+i])
    flux[i]=.5*((nu[i]+nu[j])*du+(dn[i]+dn[j])*grad[i])
    de[i]=.5*grad[i]*du
    de2[i]=.5*grad[i]*du2+.25*du*du
  }
  for(let i=0;i<N;i++){
    const j=left(i),u=z[i],v=2*N+i
    const e1=sn[i]*u+de[i]+de[j]
    const e2=sn[i]*z[S+i]+.5*(cs[i]*u*u+z[N+i]**2)+de2[i]+de2[j]
    d[N+i]=n*(flux[i]-flux[j])-nu[i]*cs[i]*u-dn[i]*sn[i]
    d[v]=z[v+N];d[S+v]=z[S+v+N]
    const lap=o=>n*n*(z[o+j]+z[o+right(i)]-2*z[o+i])-.36*z[o+i]
    d[v+N]=lap(2*N)-g*(nu[i]*e1+dn[i]*ee[i])
    d[S+v+N]=lap(S+2*N)-g*(nu[i]*e2+dn[i]*e1+d2n[i]*ee[i])
  }
  for(let i=0;i<N;i++){
    const j=right(i)
    flux[i]=.5*((nu[i]+nu[j])*n*(z[S+j]-z[S+i])+(dn[i]+dn[j])*n*(z[j]-z[i])+(d2n[i]+d2n[j])*grad[i])
  }
  for(let i=0;i<N;i++)
    d[S+N+i]=n*(flux[i]-flux[left(i)])-nu[i]*(cs[i]*z[S+i]-.5*sn[i]*z[i]**2)-dn[i]*cs[i]*z[i]-d2n[i]*sn[i]
  for(let o=2*S;o<size;o+=S){
    for(let i=0;i<N;i++)dn[i]=Math.exp(z[o+2*N+i])
    for(let i=0;i<N;i++){
      const j=right(i),r=n*(z[o+j]-z[o+i]+(j===0?2*Math.PI:0))
      flux[i]=.5*(dn[i]+dn[j])*r;de[i]=.25*r*r
    }
    for(let i=0;i<N;i++){
      const j=left(i),r=o+i,p=z[r+N],v=r+2*N
      d[r]=dn[i]*p
      d[r+N]=n*(flux[i]-flux[j])-dn[i]*Math.sin(z[r])
      d[v]=z[v+N]
      d[v+N]=n*n*(z[o+2*N+j]+z[o+2*N+right(i)]-2*z[v])-.36*z[v]-g*dn[i]*(1-Math.cos(z[r])+.5*p*p+de[i]+de[j])
    }
  }
}
const beta=g?1/g:0
function D(o,i){
  const j=left(i),k=right(i)
  return n*(y[o+left(j)]-8*y[o+j]+8*y[o+k]-y[o+right(k)])/12
}
function sample(t){
  let q2=0,v2=0,a=0,b=0,c=0
  for(let i=0;i<N;i++){
    const p=y[N+i],w=y[3*N+i],v=y[2*N+i],r=S+i
    q2-=y[r]*T[i]/nu[i]+beta*y[r+2*N]*B[i]
    v2+=p*(D(0,i)-T[i]*v)+beta*w*D(2*N,i)
    a+=p*D(S,i)+y[r+N]*D(0,i)
    b+=beta*(w*D(S+2*N,i)+y[r+3*N]*D(2*N,i))
    c-=T[i]*(p*(y[r+2*N]+.5*v*v)+y[r+N]*v)
  }
  const row=[t,q2/(n*M),v2/(n*M),a/(n*M),b/(n*M),c/(n*M)]
  for(let o=2*S;o<size;o+=S){
    // Use periodic differences of f-F to avoid the winding seam.
    for(let i=0;i<N;i++)tmp[i]=y[o+i]-F[i]
    let Q=0,V=0,P=0,E=0
    for(let i=0;i<N;i++){
      const j=left(i),k=right(i),r=o+i,l=y[r+2*N],w=y[r+3*N],p=y[r+N],m=Math.exp(l)
      const fx=T[i]+n*(tmp[left(j)]-8*tmp[j]+8*tmp[k]-tmp[right(k)])/12
      Q-=tmp[i]*T[i]/nu[i]+beta*(l-L[i])*B[i]
      V-=p*m*T[i]/nu[i]+beta*w*B[i]
      P-=p*fx+beta*w*D(o+2*N,i)
      const gx=n*(y[o+k]-y[r]+(k===0?2*Math.PI:0))
      E+=m*(1-Math.cos(y[r])+.5*p*p)+.25*(m+Math.exp(y[o+2*N+k]))*gx*gx+
         .5*beta*(w*w+.36*l*l+(n*(y[o+2*N+k]-l))**2)
    }
    row.push(Q/(n*M),V/(n*M),P/(n*M),E/n)
  }
  if(!row.every(Number.isFinite))throw Error('nonfinite')
  process.stdout.write(row.join(',')+'\n')
}
for(let m=0;m<=end*4*n;m++){
  if(m%(n/4)===0)sample(m*dt)
  if(m===end*4*n)break
  rhs(y);sum.set(d)
  for(let s=1;s<=3;s++){
    const h=s===3?dt:dt/2
    for(let i=0;i<size;i++)tmp[i]=y[i]+h*d[i]
    rhs(tmp)
    for(let i=0;i<size;i++)sum[i]+=(s===3?1:2)*d[i]
  }
  for(let i=0;i<size;i++)y[i]+=dt*sum[i]/6
}
