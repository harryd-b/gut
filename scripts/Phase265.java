import java.nio.file.*;
import java.util.concurrent.*;
import java.util.*;
import java.io.*;

/** Paired slice probes on exactly the Phase 264 coherent configurations. */
public class Phase265 extends Phase264 {
    static final double[] AMP={0,.125,.25,.5,.5,.5/Math.sqrt(2),.5,.5,.5};
    final double[][] rr,ii,br,bi;
    final double[][][] stats=new double[AMP.length][2][2];

    Phase265(int L,int id){
        super(L,0,id);
        int size=3*L*81;
        rr=new double[AMP.length][size]; ii=new double[AMP.length][size];
        br=new double[AMP.length][9*L]; bi=new double[AMP.length][9*L];
        for(int p=0;p<probes();p++)for(int x=0;x<L;x++)for(int j=0;j<3;j++){
            int freq=p==7?5:p==8?7:1;
            int y=((x+1)*freq)%L;
            double left=AMP[p]*trig[2*((x*freq)%L)+1],right=AMP[p]*trig[2*y+1];
            if(p==4||p==5)left=right=AMP[p];
            double mid=(left+right)/2;
            // Oriented edges +j,+j+1,-j,-j+1 on one face.
            double[] times=j==0?new double[]{mid,right,mid,left}:
                           j==2?new double[]{left,mid,right,mid}:new double[]{left,left,left,left};
            if(p==6 && j!=1)Arrays.fill(times,mid);
            for(int key=0;key<81;key++){
                int idx=(x*3+j)*81+key;
                for(int s=-1;s<=1;s+=2){
                    int dn=0; double phase=0;boolean ok=true;
                    for(int e=0,k=key;e<4;e++,k/=3){
                        int a=s*(k%3-1);
                        if(a==1)ok=false;
                        dn+=1+2*a;phase+=Math.log(2)*times[e]*(1+2*a);
                    }
                    if(!ok)continue;
                    double v=s*Math.scalb(.5,-dn/2);
                    rr[p][idx]+=v*Math.sin(phase); ii[p][idx]+=v*Math.cos(phase);
                }
            }
        }
    }

    int probes(){return L==24?AMP.length:7;}

    @Override void record(){
        for(int p=0;p<probes();p++){
            Arrays.fill(br[p],0);Arrays.fill(bi[p],0);
        }
        for(int i=0;i<V;i++)for(int j=0;j<3;j++){
            int[] e=square[3*i+j];
            int idx=(coord[i][0]*3+j)*81+40+f[e[0]]+3*f[e[1]]-9*f[e[2]]-27*f[e[3]];
            for(int p=0;p<probes();p++){
                double r=rr[p][idx],v=ii[p][idx];
                for(int a=0;a<3;a++){
                    int k=(3*a+j)*L+coord[i][a];
                    br[p][k]+=r;bi[p][k]+=v;
                }
            }
        }
        for(int p=0;p<probes();p++)for(int m=1;m<=2;m++){
            for(int a=0;a<3;a++)for(int j=0;j<3;j++){
                double rc=0,rs=0,ic=0,is=0;
                for(int x=0;x<L;x++){
                    int k=(3*a+j)*L+x,t=2*(m*x%L);
                    rc+=br[p][k]*trig[t];rs+=br[p][k]*trig[t+1];
                    ic+=bi[p][k]*trig[t];is+=bi[p][k]*trig[t+1];
                }
                // Mean over both signs of momentum.
                boolean longitudinal=a==(j+2)%3;
                stats[p][m-1][longitudinal?1:0]+=(rc*rc+rs*rs+ic*ic+is*is)/((longitudinal?3.:6.)*V);
            }
        }
    }

    @Override String collect(int id){
        int count=L<=8?1024:L<=16?512:256;
        for(int i=0;i<512*6*V;i++)move();
        StringBuilder out=new StringBuilder();
        for(int rep=0;rep<count;rep++){
            for(int i=0;i<6*V*6;i++)move();
            validate();record();
            if((rep+1)%(count/2)==0){
                for(int p=0;p<probes();p++)for(int m=1;m<=2;m++){
                    double[] row=stats[p][m-1];
                    out.append(L+","+id+","+rep/(count/2)+","+count/2+","+p+","+AMP[p]+","+m+","+row[0]/(count/2)+","+row[1]/(count/2)+"\n");
                    Arrays.fill(row,0);
                }
            }
        }
        return out.toString();
    }

    public static void main(String[] args)throws Exception{
        Path path=Paths.get("data","phase265");Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve("chains.csv")))){
            out.println("L,id,half,N,probe,amplitude,m,ST,SL");
            for(int L:new int[]{6,8,12,16,24}){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<16;i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Phase265(L,id).collect(id)));
                }
                for(Future<String> job:jobs)out.print(job.get());
                if(out.checkError())throw new IOException();
                System.out.println(L);
            }
        }finally{pool.shutdown();}
    }
}
