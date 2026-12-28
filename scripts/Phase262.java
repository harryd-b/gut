import java.nio.file.*;
import java.util.concurrent.*;
import java.util.*;
import java.io.*;

/** Importance sampling with the first six transverse Fourier amplitudes. */
public class Phase262 extends Phase261 {
    final double alphaMode;
    final int[] ix,iy;
    final double[] dx,dy,ex,ey;
    final double[] mode=new double[36];
    boolean dirty=true;
    Phase262(int L,int d,int id,double tilt,boolean guided){
        super(L,d,id+3000000,tilt,tilt/8);
        double k=2*Math.sin(Math.PI/L),v0=.5895756573;
        double a=(Math.sqrt(1+2*v0*.625*z/(.35*k*k))-1)/(2*v0);
        alphaMode=guided?a/(cube?2*V:V):0;
        int npl=edges.length/4;
        ix=new int[npl]; iy=new int[npl];
        dx=new double[npl];dy=new double[npl];ex=new double[npl];ey=new double[npl];
        int[] stride={1,L,L*L};
        for(int i=0;i<npl;i++){
            int site=edges[4*i]/3,j=edges[4*i]%3,p=(j+1)%3;
            int x=site/stride[j]%L,y=site/stride[p]%L;
            ix[i]=4*j;iy[i]=4*p+2;
            dx[i]=trig[2*((x+1)%L)]-trig[2*x];
            dy[i]=trig[2*((x+1)%L)+1]-trig[2*x+1];
            ex[i]=trig[2*y]-trig[2*((y+1)%L)];
            ey[i]=trig[2*y+1]-trig[2*((y+1)%L)+1];
        }
    }

    void resetModes(){
        Arrays.fill(mode,0);measure(mode);dirty=false;
    }

    @Override double evolve(int count,boolean warm){
        if(warm){dirty=true;return super.evolve(count,true);}
        if(alphaMode==0)return super.evolve(count,false);
        if(dirty)resetModes();
        double sum=0;
        int[] e=edges;
        double norm=8*Math.pow(Math.sin(Math.PI/L),2);
        for(int i=0;i<count;i++){
            int k=rng.nextInt(e.length/2),s=1-2*(k&1),pl=k>>1,j=4*pl;
            int a=e[j],p=e[j+1],q=e[j+2],h=e[j+3];
            int x=f[a]*s,y=f[p]*s,u=-f[q]*s,v=-f[h]*s;
            int key=40+x+3*y+9*u+27*v;
            sum+=log[key];
            if(prob[key]==0)continue;
            int l=ix[pl],r=iy[pl];
            double d=alphaMode*(norm+2*s*(dx[pl]*mode[l]+dy[pl]*mode[l+1]
                                       +ex[pl]*mode[r]+ey[pl]*mode[r+1]));
            double scaled=prob[key]*Math.exp(-d);
            double factor=1-prob[key]+scaled;
            sum+=Math.log(factor);
            if(rng.nextDouble()*factor>=scaled)continue;
            sum+=d; // telescoping nonlocal endpoint correction
            mode[l]+=s*dx[pl];mode[l+1]+=s*dy[pl];
            mode[r]+=s*ex[pl];mode[r+1]+=s*ey[pl];
            f[a]+=s;f[p]+=s;f[q]-=s;f[h]-=s;
            n+=4+2*(x+y+u+v);
        }
        double[] direct=new double[36];measure(direct);
        for(int j=0;j<12;j++){
            if(Math.abs(direct[j]-mode[j])>1e-7)throw new AssertionError();
            mode[j]=direct[j];
        }
        return sum;
    }

    String bulk(int id,int guide){
        int reps=L==8?48:L==12?24:L==16?12:6;
        StringBuilder out=new StringBuilder();
        evolve(384*edges.length/2,true);
        for(int rep=0;rep<reps;rep++){
            evolve(16*edges.length/2,true);
            int[] initial=f.clone();int start=n;
            double lw=0;
            int last=0;
            for(int T:new int[]{8,16,32,64}){
                double[] obs=new double[6];
                for(int lag=-2;lag<=2;lag++){
                    int t=T/2+lag;
                    // Record the preceding prefix weight at the midpoint
                    // in the next window. Times must only advance.
                    if(t<last)throw new AssertionError();
                    if(t>last)lw+=evolve(events(t-last),false);
                    last=t;
                    double[] m=new double[36];measure(m);
                    if(lag<=0)modes[-lag]=m;
                    if(lag>=0)for(int j=0;j<24;j++)
                        obs[3*(j/12)+lag]+=m[j]*modes[lag][j]/(6*V);
                    if(lag==0 && T>8)writeRow(out,id,guide,rep,T/2,lw+b*(n-start),previous);
                }
                previous=obs;
            }
            lw+=evolve(events(64-last),false);
            writeRow(out,id,guide,rep,64,lw+b*(n-start),previous);
            check();
            System.arraycopy(initial,0,f,0,f.length); n=start;
        }
        return out.toString();
    }
    double[] previous;
    void writeRow(StringBuilder out,int id,int guide,int rep,int t,double lw,double[] obs){
        out.append(L+","+z+","+guide+","+id+","+rep+","+t+","+lw);
        for(double val:obs)out.append(","+val);
        out.append("\n");
    }
    public static void main(String[] args)throws Exception{
        Path path=Paths.get("data","phase262");
        Files.createDirectories(path);
        boolean test=args[0].equals("cube");
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve(test?"cube.csv":"paths.csv")))){
            out.println(test?"d,b,id,N,T,w,w2,n,C0,C4":"L,z,guide,id,rep,T,logw,C10,C12,C14,C20,C22,C24");
            int tag=0;
            for(int L:test?new int[]{2}:new int[]{8,12,16,24})
            for(int j=0;j<(test?2:4);j++){
                int dist=test?j:0,seed=100*(++tag),guide=j==1||test||j==2?1:0;
                double z=test||j<2?.025:j==2?.01:0;
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<16;i++){
                    int id=i;
                    jobs.add(pool.submit(()->{
                        Phase262 sim=new Phase262(L,dist,seed+id,z,guide==1);
                        return test?sim.sample(id):sim.bulk(id,guide);
                    }));
                }
                for(Future<String> job:jobs)out.print(job.get());
                if(out.checkError())throw new IOException();
                System.out.println(L+" "+dist+" "+z+" "+guide);
            }
        }finally{pool.shutdown();}
    }
}
