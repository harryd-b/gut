import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.io.*;

/** Continuous time paths for signed mobile endpoints, including pair creation. */
public class Phase269 extends Phase260 {
    static final int[] lag={0,1,2,4,8,16,32,64};
    static final int P=10;
    static final double[] Y={0,.125,.5,.5,1}, R={0,1,1,.25,1};
    final int arm;
    final int[] charge,back;
    final int[][] coord;
    final double[][] plane;
    final double[] sine=new double[81],curl=new double[81],jump=new double[54];
    final long[] moves=new long[3];
    int Nq;
    Phase269(int l,int model,int id){
        super(l,0,32000000+model*1000+id);
        arm=model;charge=new int[V];back=new int[3*V];
        if(arm==4){f[0]=1;n=1;charge[0]=1;charge[1]=-1;Nq=2;}
        for(int e=0;e<3*V;e++)back[3*next[e]+e%3]=e;
        coord=new int[V][3];plane=new double[3*L][P];
        for(int i=0;i<V;i++)for(int a=0,r=1;a<3;a++,r*=L)coord[i][a]=i/r%L;
        for(int key=0;key<81;key++){
            int t=0;boolean up=true,dn=true;
            for(int j=0,k=key;j<4;j++,k/=3){
                int a=k%3-1;t+=a;
                if(a==1)up=false;
                if(a==-1)dn=false;
            }
            double r=up?Math.scalb(1.,-2-t):0,s=dn?Math.scalb(1.,-2+t):0;
            sine[key]=(r-s)/2;curl[key]=Math.min(1,r*r)-Math.min(1,s*s);
        }
        if(model!=0)for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)for(int h=-1;h<=1;h++)
            for(int dir=0;dir<2;dir++){
                int s=1-2*dir;
                if(a==s||b==s||h==-s)continue;
                if(arm==4&&2+2*s*(b-h)!=0)continue;
                jump[2*(13+a+3*b+9*h)+dir]=Math.min(1,Math.scalb(1.,-1-2*s*a)*Math.pow(Y[arm],2+2*s*(b-h)));
            }
    }
    void event(){
        if(arm==0||rng.nextInt(arm==3?5:2)!=0){move();return;}
        int k=rng.nextInt(6*V),e=k/2,x=e/3,y=next[e],dir=k&1,s=1-2*dir;
        int idx=2*(13+f[e]+3*charge[x]+9*charge[y]);
        if(rng.nextDouble()>=jump[idx+dir])return;
        int dn=1+2*s*f[e],dc=2+2*s*(charge[x]-charge[y]);
        moves[1+dc/2]++;
        f[e]+=s;charge[x]+=s;charge[y]-=s;n+=dn;Nq+=dc;
        if(Math.abs(f[e])>1||Math.abs(charge[x])>1||Math.abs(charge[y])>1)throw new AssertionError();
    }
    void validate(){
        int a=0,b=0,sum=0;
        for(int i=0;i<V;i++){
            int d0=0;
            for(int e=3*i;e<3*i+3;e++){
                d0+=f[e]-f[back[e]];a+=f[e]*f[e];
            }
            if(d0!=charge[i])throw new AssertionError();
            b+=d0*d0;sum+=d0;
        }
        if(sum!=0||a!=n||b!=Nq||(arm==4&&Nq!=2))throw new AssertionError();
    }
    void frame(double[][] out){
        for(double[] row:plane)Arrays.fill(row,0);
        double[] s=new double[3],g=new double[3],j=new double[3];
        for(int i=0;i<V;i++){
            double occ=0;
            for(int a=0;a<3;a++){
                int e=3*i+a;
                int[] h=square[e];
                int idx=40+f[h[0]]+3*f[h[1]]-9*f[h[2]]-27*f[h[3]];
                s[a]=sine[idx];g[a]=curl[idx];
                int k=2*(13+f[e]+3*charge[i]+9*charge[next[e]]);
                j[a]=R[arm]*(jump[k+1]-jump[k]);
                occ+=.5*(f[e]*f[e]+f[back[e]]*f[back[e]]);
            }
            for(int a=0;a<3;a++){
                int p=(a+1)%3;
                double[] b=plane[a*L+coord[i][a]];
                b[0]+=f[3*i+p];b[1]+=s[a];b[2]+=j[p];b[3]+=g[a];
                b[4]+=f[3*i+a];b[5]+=j[a];b[6]+=s[p];
                b[7]+=charge[i]*charge[i];b[8]+=occ;b[9]+=charge[i];
            }
        }
        for(int m=0;m<=2;m++)for(int a=0;a<3;a++){
            int o=a*2*P;
            double[] z=out[m];Arrays.fill(z,o,o+2*P,0);
            double co=Math.cos(Math.PI*m/L),si=Math.sin(Math.PI*m/L);
            for(int x=0;x<L;x++){
                int h=2*(m*x%L);
                double r=trig[h],t=trig[h+1],cr=co*r-si*t,ct=co*t+si*r;
                double[] b=plane[a*L+x];
                for(int l=0;l<P;l++){
                    boolean aligned=l==1||l==3;
                    z[o+2*l]+=(aligned?ct:r)*b[l];
                    z[o+2*l+1]+=(aligned?-cr:t)*b[l];
                }
            }
            double re=z[o+8],im=z[o+9];
            if(Math.abs(z[o+18]-2*si*(si*re+co*im))>1e-7||
               Math.abs(z[o+19]-2*si*(si*im-co*re))>1e-7)throw new AssertionError();
        }
    }
    static final int[][] groups={{0,1,2,3},{4,5},{6},{7,8},{9}};
    String runChain(int id){
        int count=L<=8?2048:L<=12?1536:L<=16?1024:640;
        double rate=6*V*(1+R[arm]);
        for(int t=0;t<384*rate;t++)event();
        validate();
        StringBuilder out=new StringBuilder();
        double[][][] history=new double[65][3][6*P];
        for(int half=0;half<2;half++){
            double[][][] sum=new double[3][lag.length][P*P];
            Arrays.fill(moves,0);
            double ns=0,qs=0;
            for(int t=0;t<count;t++){
                double time=0;
                while((time-=Math.log1p(-rng.nextDouble()))<.25*rate)event();
                ns+=n;qs+=Nq;
                frame(history[t%65]);
                for(int l=0;l<lag.length&&lag[l]<=t;l++)for(int m=0;m<3;m++){
                    double[] x=history[t%65][m],y=history[(t-lag[l])%65][m],b=sum[m][l];
                    for(int o=0;o<x.length;o+=2*P)for(int[] block:groups)
                        for(int i:block)for(int j:block)
                            b[P*i+j]+=x[o+2*i]*y[o+2*j]+x[o+2*i+1]*y[o+2*j+1];
                }
            }
            validate();
            for(int m=0;m<3;m++)for(int l=0;l<lag.length;l++){
                out.append(L+","+arm+","+id+","+half+","+m+","+.25*lag[l]+","+ns/(3.*V*count)+","+qs/(V*count));
                for(long u:moves)out.append(","+u/(.25*V*count));
                double[] b=sum[m][l];
                for(int[] block:groups)for(int i:block)for(int j:block)if(i<=j)
                    out.append(","+(b[P*i+j]+b[P*j+i])/(6.*V*(count-lag[l])));
                out.append("\n");
            }
        }
        return out.toString();
    }
    public static void main(String[] args)throws Exception{
        String[] names={"chains","repeat","extra","pair","check"};
        int run=args.length==0?0:Arrays.asList(names).indexOf(args[0]);
        if(run<0)throw new IllegalArgumentException();
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(Paths.get("data/phase269",names[run]+".csv")))){
            out.print("L,arm,id,half,m,tau,n,N,annihilate,hop,create");
            for(int[] block:groups)for(int i:block)for(int j:block)if(i<=j)out.print(",C"+i+j);
            out.println();
            for(int l:new int[]{6,8,12,16,24})for(int a=run==3?4:0;a<(run>=2?5:4);a++){
                if(run==4&&(a!=0||(l!=8&&l!=16)))continue;
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<(run==4?48:16);i++){
                    int id=i+run*100,arm=a;
                    jobs.add(pool.submit(()->new Phase269(l,arm,id).runChain(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(l+" "+a);
            }
        }finally{pool.shutdown();}
    }
}
