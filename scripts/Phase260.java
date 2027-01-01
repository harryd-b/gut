import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.io.*;

public class Phase260 {
    static final double[] Z={0,.0025,.025};
    final int L,V,d;
    final int[] f, next;
    final int[][] square;
    final SplittableRandom rng;
    final double[][] modes;
    final double[] trig;
    int n;

    Phase260(int l,int dist,int id){
        L=l; V=L*L*L; d=dist;
        rng=new SplittableRandom(260000000L+L*10000+d*100+id);
        f=new int[3*V]; next=new int[3*V]; square=new int[3*V][4];
        modes=new double[7][36]; trig=new double[2*L];
        for(int i=0;i<L;i++){
            trig[2*i]=Math.cos(2*Math.PI*i/L);
            trig[2*i+1]=Math.sin(2*Math.PI*i/L);
        }
        for(int i=0;i<V;i++)for(int j=0,r=1;j<3;j++,r*=L)
            next[3*i+j]=i+(i/r%L==L-1?1-L:1)*r;
        for(int i=0;i<V;i++)for(int j=0;j<3;j++){
            int p=(j+1)%3;
            square[3*i+j]=new int[]{3*i+j,3*next[3*i+j]+p,3*next[3*i+p]+j,3*i+p};
        }
        for(int i=0;i<d;i++)f[3*i]=1;
        n=d;
    }

    void check(){
        int[] div=new int[V], flux={-d,0,0};
        int cnt=0;
        for(int i=0;i<f.length;i++){
            if(Math.abs(f[i])>1)throw new AssertionError();
            cnt+=f[i]*f[i]; flux[i%3]+=f[i];
            div[i/3]+=f[i]; div[next[i]]-=f[i];
        }
        div[0]--; div[d]++;
        for(int x:div)if(x!=0)throw new AssertionError();
        for(int x:flux)if(x!=0)throw new AssertionError();
        if(cnt!=n)throw new AssertionError();
    }

    void move(){
        int k=rng.nextInt(6*V),s=1-2*(k&1);
        int[] e=square[k>>1];
        int a=e[0],b=e[1],c=e[2],h=e[3];
        if(f[a]==s||f[b]==s||f[c]==-s||f[h]==-s)return;
        int dn=4+2*s*(f[a]+f[b]-f[c]-f[h]);
        if(dn>0 && rng.nextInt(1<<dn)!=0)return;
        f[a]+=s; f[b]+=s; f[c]-=s; f[h]-=s; n+=dn;
    }

    // Uniform proposals at rate one per oriented square, including rejections.
    double step(){
        double t=0,sum=0;
        while(true){
            double h=-Math.log1p(-rng.nextDouble())/(6*V);
            if(t+h>=1)return sum+(1-t)*n;
            sum+=h*n; t+=h; move();
        }
    }

    static final int N=32;

    void measure(double[] a){
        int[] bins=new int[6*L];
        for(int i=0;i<V;i++)for(int j=0,r=1;j<3;j++,r*=L)
            for(int p=1;p<=2;p++)bins[(2*j+p-1)*L+i/r%L]+=f[3*i+(j+p)%3];
        for(int m=1;m<=3;m++)for(int b=0;b<6;b++)for(int x=0;x<L;x++){
            int k=12*(m-1)+2*b,y=2*(m*x%L);
            a[k]+=bins[b*L+x]*trig[y]; a[k+1]+=bins[b*L+x]*trig[y+1];
        }
    }

    static class Walker {
        int[] state;
        int n,origin;
        double integral;
        double[][] history=new double[7][];
        Walker(int[] s,int count,int id){state=s.clone();n=count;origin=id;}
        Walker copy(){
            Walker w=new Walker(state,n,origin);
            w.history=history.clone();
            return w;
        }
    }

    Walker[] resample(Walker[] pop,double z){
        double[] cdf=new double[N];
        double sum=0;
        for(int i=0;i<N;i++)cdf[i]=sum+=Math.exp(-z*pop[i].integral/2);
        double x=rng.nextDouble();
        Walker[] next=new Walker[N];
        for(int i=0,j=0;i<N;i++){
            while(j<N-1 && cdf[j]<(x+i)*sum/N)j++;
            next[i]=pop[j].copy();
        }
        return next;
    }

    void report(StringBuilder out,int id,Walker[] pop,double z,int smc){
        double[] mass=new double[N], c=new double[12];
        double sum=0;
        for(Walker w:pop){
            double weight=smc==1?1:Math.exp(-z*w.integral/2);
            sum+=weight;
            mass[w.origin]+=weight;
            for(int m=0;m<3;m++)for(int lag=0;lag<=3;lag++)
                for(int b=m*12;b<(m+1)*12;b++)
                    c[4*m+lag]+=weight*w.history[3-lag][b]*w.history[3+lag][b]/(6*V);
        }
        double sq=0;
        for(double x:mass)sq+=x*x;
        out.append(L+","+id+","+z+","+smc+","+sum+","+sq);
        for(double x:c)out.append(","+x);
        out.append("\n");
    }

    String run(int id){
        StringBuilder out=new StringBuilder();
        Walker[] init=new Walker[N];
        for(int i=0;i<512*6*V;i++)move();
        for(int i=0;i<N;i++){
            for(int t=0;t<16*6*V;t++)move();
            check();
            init[i]=new Walker(f,n,i);
        }
        for(double z:Z){
            Walker[] pop=new Walker[N];
            for(int i=0;i<N;i++)pop[i]=init[i].copy();
            for(int block=0;block<16;block++){
                for(Walker w:pop){
                    System.arraycopy(w.state,0,f,0,f.length); n=w.n;
                    w.integral+=step()-1.15*V;
                    if(block%2==1 && block<15){
                        double[] a=new double[36]; measure(a);
                        w.history[block/2]=a;
                    }
                    if(block==15)check();
                    w.n=n; System.arraycopy(f,0,w.state,0,f.length);
                }
                if(z>0)pop=resample(pop,z);
            }
            if(z==0)for(double q:Z)report(out,id,pop,q,0);
            else report(out,id,pop,z,1);
        }
        return out.toString();
    }

    public static void main(String[] args)throws Exception{
        Path path=Paths.get("data","phase260");
        Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve("pop.csv")))){
            out.println("L,id,z,smc,sum,sq,c10,c14,c18,c112,c20,c24,c28,c212,c30,c34,c38,c312");
            for(int L:new int[]{16,24,32}){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<16;i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Phase260(L,0,id).run(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(L);
            }
        }finally{pool.shutdown();}
    }
}
