import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;

public class Phase257 {
    static String run(int L,int a,int chain) {
        int V=L*L*L;
        long seed=457000000L+100000*L+10000*a+chain;
        SplittableRandom rng=new SplittableRandom(seed), obs=new SplittableRandom(seed+10000000);
        int[] next=new int[6*V], edge=new int[6*V], F=new int[3*V], bins=new int[9*L];
        int[][] coord=new int[3][V];
        for(int i=0;i<V;i++)for(int j=0,r=1;j<3;j++,r*=L){
            int x=coord[j][i]=i/r%L, k=6*i+2*j;
            next[k]=i+(x==L-1?1-L:1)*r;
            next[k+1]=i+(x==0?L-1:-1)*r;
            edge[k]=3*i+j;edge[k+1]=3*next[k+1]+j;
        }
        double[][] cos=new double[5][L],sin=new double[5][L];
        for(int m=0;m<=4;m++)for(int x=0;x<L;x++){
            cos[m][x]=Math.cos(2*Math.PI*m*x/L);
            sin[m][x]=Math.sin(2*Math.PI*m*x/L);
        }
        int head=0,tail=0,den=a==1?6:2,thin=a==1?512:8;
        int steps=a==1?48000000:100000000;
        StringBuilder result=new StringBuilder();
        for(int part=-1;part<2;part++){
            int count=part<0?steps/8:steps/2;
            int hits=0,samples=0;
            double[] power=new double[5];
            double mobility=0;
            for(int t=0;t<count;t++){
                if(head==tail)head=tail=rng.nextInt(V);
                int dir=rng.nextInt(6),k=6*head+dir,e=edge[k],s=1-2*(dir&1);
                if(F[e]==-s || (F[e]==0 && rng.nextInt(den)==0)){
                    F[e]+=s;
                    for(int j=0;j<3;j++)bins[(3*j+dir/2)*L+coord[j][e/3]]+=s;
                    head=next[k];
                }
                if(head!=tail || ++hits%thin!=0 || part<0) continue;
                samples++;
                for(int j=0;j<3;j++)for(int p=0;p<3;p++){
                    int base=(3*j+p)*L;
                    if(p==j){
                        for(int x=1;x<L;x++)if(bins[base+x]!=bins[base])throw new AssertionError();
                        power[0]+=bins[base]*bins[base]/(3.*L);
                    } else for(int m=1;m<=4;m++){
                        double re=0,im=0;
                        for(int x=0;x<L;x++){
                            re+=cos[m][x]*bins[base+x];im+=sin[m][x]*bins[base+x];
                        }
                        power[m]+=(re*re+im*im)/(6.*V);
                    }
                }
                // Both directions, averaged over random elementary squares.
                for(int test=0;test<12;test++){
                    int i=obs.nextInt(V), j=obs.nextInt(3),p=(j+1)%3;
                    int b=F[3*i+j],c=F[3*next[6*i+2*j]+p];
                    int d=-F[3*next[6*i+2*p]+j],e0=-F[3*i+p];
                    for(int sign=-1;sign<=1;sign+=2){
                        if(b==sign||c==sign||d==sign||e0==sign)continue;
                        int old=Math.abs(b)+Math.abs(c)+Math.abs(d)+Math.abs(e0);
                        mobility+=old>=2?1.:old==1?1./(den*den):1./(den*den*den*den);
                    }
                }
            }
            int[] div=new int[V];
            for(int i=0;i<3*V;i++){div[i/3]+=F[i];div[next[2*i]]-=F[i];}
            div[tail]--;div[head]++;
            for(int d:div)if(d!=0)throw new AssertionError();
            if(part<0)continue;
            if(samples==0)throw new AssertionError();
            result.append(L+","+a+","+chain+","+seed+","+part+","+count+","+hits+","+samples+","+mobility/(24*samples));
            for(double S:power)result.append(","+S/samples);
            result.append("\n");
        }
        return result.toString();
    }
    public static void main(String[] args)throws Exception{
        Path path=Paths.get("data","phase257");
        Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve("chains.csv")))){
            out.println("L,a,chain,seed,half,attempts,closed,samples,mobility,W,S1,S2,S3,S4");
            for(int L:new int[]{8,12,16,24})for(int a:new int[]{1,2}){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<16;i++){
                    int id=i;
                    jobs.add(pool.submit(()->run(L,a,id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                out.flush();
                if(out.checkError())throw new IOException();
                System.out.println(L+" "+a);
            }
        }finally{pool.shutdown();}
    }
}
