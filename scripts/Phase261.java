import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.io.*;

public class Phase261 extends Phase260 {
    static final double RATE=1.04;
    final boolean cube;
    final double z,b;
    final int[] edges;
    final double[] prob=new double[81], log=new double[81];
    final Map<Integer,double[]> cdfs=new HashMap<>();

    Phase261(int L,int d,int id,double tilt,double guide){
        super(L,d,id+3000);
        cube=L==2; z=tilt; b=guide;
        edges=new int[cube?24:12*V];
        int h=0;
        for(int[] e:square){
            if(cube && (next[e[0]]<e[0]/3 || next[e[3]]<e[3]/3))continue;
            for(int j:e)edges[h++]=j;
        }
        if(h!=edges.length)throw new AssertionError();
        for(int i=0;i<81;i++){
            int occ=0,dn=0; boolean ok=true;
            for(int j=0,k=i;j<4;j++,k/=3){
                int f0=k%3-1;
                occ+=f0*f0; dn+=1+2*f0;
                if(f0==1)ok=false;
            }
            double r=ok?Math.min(1,Math.scalb(1.,-dn)):0;
            double jump=r*Math.exp(-b*dn)/RATE;
            double stay=1-(r+z*(occ-(cube?0:1.588))/(cube?8:16))/RATE;
            if(stay<0)throw new AssertionError();
            prob[i]=jump/(stay+jump);
            log[i]=Math.log(stay+jump);
        }
    }

    // One Poisson variate per segment. Sum from the mode out to 14 sigma.
    int events(int dt){
        double lambda=dt*RATE*edges.length/2;
        int mode=(int)lambda,span=(int)(14*Math.sqrt(lambda))+32;
        int lo=Math.max(0,mode-span);
        double[] c=cdfs.computeIfAbsent(dt,t->{
            double[] p=new double[mode+span-lo+1];
            p[mode-lo]=1;
            for(int i=mode;i>lo;i--)p[i-lo-1]=p[i-lo]*i/lambda;
            for(int i=mode;i<mode+span;i++)p[i-lo+1]=p[i-lo]*lambda/(i+1);
            for(int i=1;i<p.length;i++)p[i]+=p[i-1];
            return p;
        });
        double x=rng.nextDouble()*c[c.length-1];
        int i=0,j=c.length-1;
        while(i<j){
            int m=(i+j)>>>1;
            if(c[m]>x)j=m;else i=m+1;
        }
        return i+lo;
    }

    double evolve(int count,boolean warm){
        double sum=0;
        int[] e=edges;
        for(int i=0;i<count;i++){
            int k=rng.nextInt(e.length/2),s=1-2*(k&1),j=(k>>1)*4;
            int a=e[j],p=e[j+1],q=e[j+2],h=e[j+3];
            int x=f[a]*s,y=f[p]*s,u=-f[q]*s,v=-f[h]*s;
            if(warm){
                if(x==1||y==1||u==1||v==1)continue;
                int dn=4+2*(x+y+u+v);
                if(dn>0 && rng.nextInt(1<<dn)!=0)continue;
            }else{
                int key=40+x+3*y+9*u+27*v;
                sum+=log[key];
                if(prob[key]==0 || rng.nextDouble()>=prob[key])continue;
            }
            f[a]+=s; f[p]+=s; f[q]-=s; f[h]-=s;
            n+=4+2*(x+y+u+v);
        }
        return sum;
    }

    String sample(int id){
        int reps=cube?1024:(z>.01?4:10);
        evolve((cube?128:512)*edges.length/2,true);
        StringBuilder out=new StringBuilder();
        double[][] sums=new double[3][5];
        for(int rep=0;rep<reps;rep++){
            evolve((cube?8:24)*edges.length/2,true);
            int[] init=f.clone(); int start=n;
            double w=0;
            int last=0;
            double[][] obs=new double[3][6];
            for(int t:new int[]{28,30,32,34,36,60,62,64,66,68,124,126,128,130,132,256}){
                w+=evolve(events(t-last),false); last=t;
                if(t==64||t==128||t==256){
                    check();
                    int slot=t==64?0:t==128?1:2;
                    double lw=w+b*(n-start);
                    if(cube){
                        double a=Math.exp(lw);
                        double[] row=sums[slot];
                        row[0]+=a;row[1]+=a*a;row[2]+=a*obs[slot][0];
                        row[3]+=a*obs[slot][1];row[4]+=a*obs[slot][2];
                    }else{
                        out.append(L+","+z+","+id+","+rep+","+t+","+lw);
                        for(double val:obs[slot])out.append(","+val);
                        out.append("\n");
                    }
                }
                if(t==256)break;
                int slot=t<40?0:t<80?1:2;
                int lag=t-(32<<slot);
                double[] m=new double[36];
                if(cube){m[0]=f[1];}
                else measure(m);
                if(lag<=0)modes[-lag/2]=m;
                if(lag>=0){
                    if(cube){
                        if(lag==0){
                            obs[slot][0]=n;
                            obs[slot][1]=m[0]*m[0];
                        }
                        if(lag==2)obs[slot][2]=m[0]*modes[1][0];
                    }else for(int k=0;k<24;k++)
                        obs[slot][3*(k/12)+lag/2]+=m[k]*modes[lag/2][k]/(6*V);
                }
            }
            System.arraycopy(init,0,f,0,f.length); n=start;
        }
        if(cube)for(int j=0;j<3;j++){
            out.append(d+","+b+","+id+","+reps+","+(64<<j));
            for(double val:sums[j])out.append(","+val);
            out.append("\n");
        }
        return out.toString();
    }

    public static void main(String[] args)throws Exception{
        Path path=Paths.get("data","phase261");
        Files.createDirectories(path);
        boolean test=args[0].equals("cube"), matched=args[0].equals("matched");
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve(test?"cube.csv":matched?"matched.csv":"paths.csv")))){
            out.println(test?"d,b,id,N,T,w,w2,n,C0,C4":"L,z,id,rep,T,logw,C10,C14,C18,C20,C24,C28");
            int tag=matched?10:0;
            for(int L:test?new int[]{2}:new int[]{16,24,32})
            for(int d=0;d<=(test?1:0);d++)for(int j=0;j<(matched?1:2);j++){
                double z=matched?.0025:test||j==1?.025:.0005;
                double b=test && j==0?0:z/8;
                int dist=d,seed=100*(++tag);
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<16;i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Phase261(L,dist,seed+id,z,b).sample(id)));
                }
                for(Future<String> job:jobs)out.print(job.get());
                if(out.checkError())throw new IOException();
                System.out.println(L+" "+d+" "+z+" "+b);
            }
        }finally{pool.shutdown();}
    }
}
