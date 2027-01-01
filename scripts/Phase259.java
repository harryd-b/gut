import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.io.*;

public class Phase259 {
    static final double[] Z={0,.01,.025};
    final int L,V,d;
    final int[] f, next;
    final int[][] square;
    final SplittableRandom rng;
    final double[][] modes;
    final double[] trig;
    int n;

    Phase259(int l,int dist,int id){
        L=l; V=L*L*L; d=dist;
        rng=new SplittableRandom(259000000L+L*10000+d*100+id);
        f=new int[3*V]; next=new int[3*V]; square=new int[3*V][4];
        modes=new double[9][12]; trig=new double[2*L];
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

    void measure(int t){
        double[] a=modes[t]; Arrays.fill(a,0);
        for(int i=0;i<V;i++)for(int j=0,r=1;j<3;j++,r*=L){
            int x=2*(i/r%L);
            for(int p=1;p<=2;p++){
                int k=4*j+2*(p-1),b=f[3*i+(j+p)%3];
                a[k]+=b*trig[x]; a[k+1]+=b*trig[x+1];
            }
        }
    }

    String run(int id){
        int count=(d==0?1024:384)*(L<=6?2:1);
        for(int i=0;i<128*6*V;i++)move();
        double[][] sums=new double[3][9];
        for(int rep=0;rep<count;rep++){
            double I=0,I4=0;
            for(int t=1;t<=8;t++){
                I+=step()-1.15*V;
                if(t==4)I4=I;
                if(d==0)measure(t);
            }
            check();
            for(int j=0;j<3;j++){
                double[] row=sums[j];
                double u=Math.exp(-Z[j]*I4/2),w=Math.exp(-Z[j]*I/2);
                row[0]+=u; row[1]+=u*u; row[2]+=w; row[3]+=w*w;
                if(d==0){
                    int k=4;
                    for(int dt:new int[]{0,1,2,4,6}){
                        double c=0;
                        for(int b=0;b<12;b++)c+=modes[4-dt/2][b]*modes[4+(dt+1)/2][b];
                        row[k++]+=w*c/(6*V);
                    }
                }
            }
        }
        StringBuilder s=new StringBuilder();
        for(int j=0;j<3;j++){
            if(d==0)for(int b=4;b<9;b++)if(sums[j][b]==0)throw new AssertionError();
            s.append(L+","+d+","+id+","+count+","+Z[j]);
            for(double x:sums[j])s.append(","+x);
            s.append("\n");
        }
        return s.toString();
    }

    public static void main(String[] args)throws Exception{
        Path path=Paths.get("data","phase259");
        Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve("samples.csv")))){
            out.println("L,d,id,N,z,u,u2,w,w2,C0,C1,C2,C4,C6");
            for(int L:new int[]{4,6,8,10})for(int d=0;d<=L/2;d++){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<16;i++){
                    int id=i,dist=d;
                    jobs.add(pool.submit(()->new Phase259(L,dist,id).run(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(L+" "+d);
            }
        }finally{pool.shutdown();}
    }
}
