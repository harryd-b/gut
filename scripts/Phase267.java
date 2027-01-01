import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;

public class Phase267 extends Phase262 {
    Phase267(int l,int id,int arm){
        super(l,0,11000000+id+arm*100,new double[]{0,.01,.025}[arm],true);
    }
    String paths(int id){
        evolve(384*edges.length/2,true);
        StringBuilder out=new StringBuilder();
        int reps=L==8?192:L==12?72:40;
        for(int i=0;i<reps;i++){
            evolve(16*edges.length/2,true);
            int[] init=f.clone();int start=n;
            int last=0;
            double w=0;
            // Each prefix contracts against the undeformed state at both ends.
            double[] prev=null;
            for(int T:new int[]{16,32}){
                double[] obs=new double[6];
                for(int j=-2;j<=2;j++){
                    int t=T/2+j;
                    w+=evolve(events(t-last),false);last=t;
                    double[] m=new double[36];measure(m);
                    if(j<=0)modes[-j]=m;
                    if(j>=0)for(int k=0;k<24;k++)obs[3*(k/12)+j]+=m[k]*modes[j][k]/(6*V);
                    if(j==0&&T==32)row(out,id,i,16,w+b*(n-start),prev);
                }
                prev=obs;
            }
            w+=evolve(events(32-last),false);
            row(out,id,i,32,w+b*(n-start),prev);
            check();
            System.arraycopy(init,0,f,0,f.length); n=start;
        }
        return out.toString();
    }
    void row(StringBuilder out,int id,int i,int T,double w,double[] a){
        out.append(L+","+z+","+id+","+i+","+T+","+w);
        for(double x:a)out.append(","+x);
        out.append("\n");
    }
    static String histogram(int l,int id,int shift){
        int v=l*l*l;
        SplittableRandom r=new SplittableRandom(2670000000L+100*l+id+10000*shift);
        double create=.5*Math.exp(-.05*shift);
        int[] next=new int[6*v],edge=new int[6*v],f=new int[3*v],flux=new int[3];
        for(int i=0;i<v;i++)for(int j=0,s=1;j<3;j++,s*=l){
            int x=i/s%l,k=6*i+2*j;
            next[k]=i+(x==l-1?1-l:1)*s;next[k+1]=i+(x==0?l-1:-1)*s;
            edge[k]=3*i+j;edge[k+1]=3*next[k+1]+j;
        }
        int head=0,tail=0;
        StringBuilder out=new StringBuilder();
        for(int part=-1;part<2;part++){
            int[] h=new int[l*l+1];
            for(int t=0;t<(part<0?10000000:40000000);t++){
                if(head==tail)head=tail=r.nextInt(v);
                int dir=r.nextInt(6),k=6*head+dir,e=edge[k],s=1-2*(dir&1);
                if(f[e]==-s||(f[e]==0&&(shift==0?r.nextBoolean():r.nextDouble()<create))){
                    f[e]+=s;flux[dir/2]+=s;head=next[k];
                }
                if(head==tail)for(int x:flux){
                    if(x%l!=0)throw new AssertionError();
                    h[Math.abs(x/l)]++;
                }
            }
            int[] div=new int[v],sum=new int[3];
            for(int e=0;e<f.length;e++){
                div[e/3]+=f[e];div[next[2*e]]-=f[e];sum[e%3]+=f[e];
            }
            div[tail]--;div[head]++;
            for(int x:div)if(x!=0)throw new AssertionError();
            if(!Arrays.equals(sum,flux))throw new AssertionError();
            if(part>=0)for(int j=0;j<h.length;j++)if(h[j]>0)
                out.append((shift==0?"":shift+",")+l+","+id+","+part+","+j+","+h[j]+"\n");
        }
        return out.toString();
    }
    public static void main(String[] args)throws Exception{
        boolean scan=args.length>0&&args[0].equals("scan");
        boolean hist=scan||args.length>0&&args[0].equals("hist");
        ExecutorService pool=Executors.newFixedThreadPool(16);
        Path file=Paths.get("data/phase267",scan?"scan.csv":hist?"hist.csv":"paths.csv");
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(file))){
            out.println(hist?(scan?"shift,":"")+"L,id,half,W,count":"L,u,id,rep,T,logw,C10,C12,C14,C20,C22,C24");
            for(int l:hist?new int[]{8,12,16,24}:new int[]{8,12,16})
                for(int a=0;a<(scan?4:hist?1:3);a++){
                    if(scan&&l==24)continue;
                    int shift=scan?new int[]{-2,-1,1,2}[a]:0;
                    List<Future<String>> jobs=new ArrayList<>();
                    for(int i=0;i<16;i++){
                        int id=i,arm=a;
                        jobs.add(pool.submit(()->hist?histogram(l,id,shift):new Phase267(l,id,arm).paths(id)));
                    }
                    for(Future<String> j:jobs)out.print(j.get());
                    if(out.checkError())throw new IOException();
                    System.out.println(l+" "+a);
                }
        }finally{pool.shutdown();}
    }
}
