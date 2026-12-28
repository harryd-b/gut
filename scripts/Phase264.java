import java.nio.file.*;
import java.util.concurrent.*;
import java.util.*;
import java.io.*;

/** Equal-time matrix elements in the coherent count state. */
public class Phase264 extends Phase260 {
    final int wind;
    final int[][] coord;
    final double[][] bins,means,local;
    final double[][] aux=new double[2][3];
    final double[][][] sum=new double[2][2][6];
    Phase264(int L,int w,int id){
        super(L,0,5000000+w*100+id);
        wind=w;
        for(int x=0;x<L;x++)f[3*x]=w;
        n=L*w;
        coord=new int[V][3];
        for(int i=0;i<V;i++)for(int j=0,r=1;j<3;j++,r*=L)coord[i][j]=i/r%L;
        local=new double[2][3*V];bins=new double[2][9*L];means=new double[2][3];
    }

    void validate(){
        int[] div=new int[V], flux={-wind*L,0,0};
        int nn=0;
        for(int i=0;i<f.length;i++){
            div[i/3]+=f[i];div[next[i]]-=f[i];flux[i%3]+=f[i];nn+=f[i]*f[i];
            if(Math.abs(f[i])>1)throw new AssertionError();
        }
        for(int x:flux)if(x!=0)throw new AssertionError();
        for(int x:div)if(x!=0)throw new AssertionError();
        if(nn!=n || n%2!=0)throw new AssertionError();
    }

    void record(){
        double[] electric=new double[36];measure(electric);
        for(int h=0;h<2;h++){Arrays.fill(bins[h],0);Arrays.fill(means[h],0);}
        for(int i=0;i<V;i++)for(int j=0;j<3;j++){
            int[] e=square[3*i+j];
            int a=f[e[0]],b=f[e[1]],c=-f[e[2]],d=-f[e[3]];
            int t=a+b+c+d;
            double up=(a==1||b==1||c==1||d==1)?0:Math.scalb(1.,-2-t);
            double dn=(a==-1||b==-1||c==-1||d==-1)?0:Math.scalb(1.,-2+t);
            double s=(up-dn)/2,cos=(up+dn)/2;
            for(int h=0;h<2;h++){
                double sign=h==1 && (t&1)!=0?-1:1;
                local[h][3*i+j]=sign*s;
                means[h][j]+=sign*cos/V;
                for(int p=0;p<3;p++)bins[h][(3*p+j)*L+coord[i][p]]+=sign*s;
            }
        }
        // Only a shared edge can correlate two local ratios in the coherent state.
        for(int h=0;h<2;h++)for(int i=0;i<V;i++)for(int j=0;j<3;j++){
            double[] v=local[h];
            double value=v[3*i+j]/(3*V);
            aux[h][0]+=value*v[3*i+j];
            aux[h][1]+=value*(v[3*next[3*i+j]+j]+v[3*next[3*i+(j+1)%3]+j])/2;
            aux[h][2]+=value*v[3*next[3*i+(j+2)%3]+j];
        }
        for(int h=0;h<2;h++)for(int m=1;m<=2;m++){
            double[] row=sum[h][m-1];
            for(double u:means[h]){row[0]+=u/3;row[1]+=u*u/3;}
            for(int p=0;p<3;p++)for(int j=0;j<3;j++){
                double re=0,im=0;
                for(int x=0;x<L;x++){
                    int k=2*(m*x%L);
                    double v=bins[h][(3*p+j)*L+x];
                    re+=v*trig[k];im+=v*trig[k+1];
                }
                if(p==(j+2)%3){row[4]+=(re*re+im*im)/(3*V);continue;}
                int offset=12*(m-1)+4*p+(p==j?0:2);
                double er=electric[offset],ei=electric[offset+1];
                row[2]+=(er*er+ei*ei)/(6*V);
                row[3]+=(re*re+im*im)/(6*V);
                // Recover the mean bracket independently from the cross moment.
                double sn=trig[2*m+1],cs=1-trig[2*m];
                row[5]+=(p==j?1:-1)*((er*re+ei*im)*cs+(er*im-ei*re)*sn)/(cs*6*V);
            }
        }
    }

    String collect(int id){
        int count=L<=8?1024:L<=16?512:256;
        for(int i=0;i<512*6*V;i++)move();
        StringBuilder out=new StringBuilder();
        for(int rep=0;rep<count;rep++){
            for(int i=0;i<6*V*6;i++)move();
            validate();record();
            if((rep+1)%(count/2)==0){
                // Only a shared edge can correlate two local ratios in the coherent state.
        for(int h=0;h<2;h++)for(int i=0;i<V;i++)for(int j=0;j<3;j++){
            double[] v=local[h];
            double value=v[3*i+j]/(3*V);
            aux[h][0]+=value*v[3*i+j];
            aux[h][1]+=value*(v[3*next[3*i+j]+j]+v[3*next[3*i+(j+1)%3]+j])/2;
            aux[h][2]+=value*v[3*next[3*i+(j+2)%3]+j];
        }
        for(int h=0;h<2;h++)for(int m=1;m<=2;m++){
                    double[] row=sum[h][m-1];
                    out.append(L+","+wind+","+id+","+(rep/(count/2))+","+count/2+","+h+","+m);
                    for(double x:row)out.append(","+x/(count/2));
                    for(double x:aux[h])out.append(","+x/(count/2));
                    if(m==2)Arrays.fill(aux[h],0);
                    out.append("\n");Arrays.fill(row,0);
                }
            }
        }
        return out.toString();
    }

    public static void main(String[] args)throws Exception{
        boolean repeat=args.length>0 && args[0].equals("repeat");
        Path path=Paths.get("data","phase264");Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve(repeat?"repeat.csv":"chains.csv")))){
            out.println("L,wind,id,half,N,twist,m,C,C2,SD,ST,SL,cross,self,edge,stack");
            for(int L:repeat?new int[]{16}:new int[]{6,8,12,16,24})for(int w=0;w<=(repeat?0:1);w++){
                int wind=w;
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<(repeat?64:16);i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Phase264(L,wind,id+(repeat?1000:0)).collect(id)));
                }
                for(Future<String> job:jobs)out.print(job.get());
                if(out.checkError())throw new IOException();
                System.out.println(L+" "+w);
            }
        }finally{pool.shutdown();}
    }
}
