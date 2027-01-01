import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.io.*;

// Extended ensemble: remove the current string, then integrate over all
// allowed replacements on this line. The intermediate field may exceed bounds.
public class Pair261 extends Phase260 {
    final int budget;
    Pair261(int L,int id,int offset,int budget){
        super(L,1,id+offset);
        this.budget=budget;
    }
    String collect(int id){
        int max=L/2, dist=1, sweeps=budget/V;
        double[] wt=new double[max+1], mass=new double[max+1], total=new double[max+1];
        int[] count=new int[max+1];
        for(int iter=-512;iter<sweeps;iter++){
            for(int t=0;t<6*V;t++)move();
            for(int i=0;i<dist;i++)f[3*i]--;
            int invalid=0,base=n;
            for(int i=0;i<dist;i++){
                base-=2*f[3*i]+1;
                if(f[3*i]==-2)invalid++;
            }
            double sum=0;
            for(int j=1;j<=max;j++){
                int x=f[3*(j-1)];
                if(x==-2)invalid--;
                if(x==1)invalid+=max+1;
                base+=2*x+1;
                count[j]=base;
                wt[j]=invalid==0?Math.scalb(1.,n-base):0;
                sum+=wt[j];
            }
            if(wt[dist]!=1 || count[dist]!=n)throw new AssertionError();
            if(iter>=0)for(int j=1;j<=max;j++){
                mass[j]+=wt[j]/sum;
                total[j]+=wt[j]/sum*count[j];
            }
            double draw=rng.nextDouble()*sum;
            dist=1;
            while(dist<max && draw>=wt[dist])draw-=wt[dist++];
            if(wt[dist]==0)throw new AssertionError();
            n=count[dist];
            for(int i=0;i<dist;i++)f[3*i]++;
        }
        // Verify the sampled endpoint and total flux.
        int[] div=new int[V], flux={-dist,0,0};
        int nn=0;
        for(int i=0;i<f.length;i++){
            div[i/3]+=f[i]; div[next[i]]-=f[i]; flux[i%3]+=f[i]; nn+=f[i]*f[i];
            if(Math.abs(f[i])>1)throw new AssertionError();
        }
        div[0]--; div[dist]++;
        for(int x:flux)if(x!=0)throw new AssertionError();
        for(int x:div)if(x!=0)throw new AssertionError();
        if(nn!=n)throw new AssertionError();
        StringBuilder out=new StringBuilder();
        for(int j=1;j<=max;j++)out.append(L+","+id+","+sweeps+","+j+","+mass[j]+","+total[j]+"\n");
        return out.toString();
    }

    public static void main(String[] args)throws Exception{
        String run=args.length==0?"static":args[0];
        boolean repeat=run.equals("repeat"), fresh=run.equals("fresh");
        if(!(repeat||fresh||run.equals("static")))throw new IllegalArgumentException();
        int[] sizes=repeat?new int[]{12}:fresh?new int[]{6,8,10,12}:new int[]{4,6,8,10};
        int budget=fresh||repeat?60000000:35000000,offset=repeat?7040:fresh?5040:2040;
        Path path=Paths.get("data","phase261");
        Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve(run+".csv")))){
            out.println("L,id,sweeps,d,mass,total");
            for(int L:sizes){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<(repeat?64:16);i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Pair261(L,id,offset,budget).collect(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(L);
            }
        }finally{pool.shutdown();}
    }
}
