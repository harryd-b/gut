import java.io.*;
import java.util.*;
import java.nio.file.*;
import java.util.concurrent.*;

/** Parent imaginary time, all axial probe pairs, three cyclic frames. */
public class Phase268 extends Phase264 {
    static final int P=9;
    static final int[] lag={0,1,2,4,8,16,32,64};
    final int[] back;
    final double[][] plane;
    final double[] sinB=new double[81],cosB=new double[81];
    Phase268(int l,int id){
        super(l,0,18000000+id);
        back=new int[3*V];
        for(int e=0;e<3*V;e++)back[3*next[e]+e%3]=e;
        plane=new double[3*L][11];
        for(int key=0;key<81;key++){
            int t=0;boolean up=true,dn=true;
            for(int j=0,k=key;j<4;j++,k/=3){
                int a=k%3-1;t+=a;
                if(a==1)up=false;
                if(a==-1)dn=false;
            }
            double r=up?Math.scalb(.5,-2-t):0,s=dn?Math.scalb(.5,-2+t):0;
            sinB[key]=r-s;cosB[key]=r+s;
        }
    }
    void frame(double[][] out){
        for(double[] row:plane)Arrays.fill(row,0);
        double[] u=new double[3],w=new double[3],s=new double[3],c=new double[3];
        for(int i=0;i<V;i++){
            for(int j=0;j<3;j++){
                int k=3*i+j;
                int a=f[k],b=f[back[k]];
                u[j]=.5*(a+b);w[j]=.5*(a*a+b*b);
                int[] e=square[k];
                int idx=40+f[e[0]]+3*f[e[1]]-9*f[e[2]]-27*f[e[3]];
                s[j]=sinB[idx];c[j]=cosB[idx];
            }
            double density=w[0]+w[1]+w[2];
            for(int a=0;a<3;a++){
                int p=(a+1)%3,q=(a+2)%3;
                double[] b=plane[a*L+coord[i][a]];
                b[0]+=u[p];b[1]+=s[a];b[2]+=u[p]*density;
                b[3]+=s[p];b[4]+=density;b[5]+=c[p];
                b[6]+=2*w[a]-w[p]-w[q];b[7]+=w[p]-w[q];
                b[8]+=u[p]*u[q];b[9]+=c[a]+c[q];
                b[10]+=u[q];
            }
        }
        for(int m=1;m<=2;m++)for(int a=0;a<3;a++){
            double[] z=out[m-1];int o=a*2*P;
            Arrays.fill(z,o,o+2*P,0);
            double co=Math.cos(Math.PI*m/L),si=Math.sin(Math.PI*m/L);
            for(int x=0;x<L;x++){
                int h=2*(m*x%L);
                double r=trig[h],t=trig[h+1],cr=co*r-si*t,ct=co*t+si*r;
                double[] b=plane[a*L+x];
                for(int j=0;j<P;j++){
                    z[o+2*j]+=(j==1?ct:r)*b[j];
                    z[o+2*j+1]+=(j==1?-cr:t)*b[j];
                }
                z[o+10]+=cr*b[9];z[o+11]+=ct*b[9];
            }
            if(m==1){
                double r=0,t=0;
                for(int x=0;x<L;x++){
                    double v=plane[a*L+x][10];
                    r+=v*trig[2*x];t+=v*trig[2*x+1];
                }
                double x=z[o],y=z[o+1],scale=Math.sqrt(V);
                for(int j=0;j<2;j++){
                    int k=4*a+2*j;
                    double sign=1-2*j;
                    out[2][k]=(x*x-y*y+sign*(r*r-t*t))/scale;
                    out[2][k+1]=2*(x*y+sign*r*t)/scale;
                }
            }
        }
    }
    String sample(int id){
        int count=L<=8?4096:L==12?2048:L==16?1536:1024;
        for(int i=0;i<512*6*V;i++)move();
        StringBuilder out=new StringBuilder();
        double[][][] history=new double[65][3][6*P];
        for(int half=0;half<2;half++){
            double[][][] sum=new double[2][lag.length][P*P];
            double[][] extra=new double[lag.length][4];
            for(int t=0;t<count;t++){
                double time=0;
                while((time-=Math.log1p(-rng.nextDouble()))<1.5*V)move();
                frame(history[t%65]);
                for(int l=0;l<lag.length&&lag[l]<=t;l++)for(int m=0;m<2;m++){
                    double[] x=history[t%65][m],y=history[(t-lag[l])%65][m],b=sum[m][l];
                    if(m==1){
                        double[] a=history[t%65][2],d=history[(t-lag[l])%65][2];
                        for(int j=0;j<2;j++)for(int p=0;p<3;p++)for(int h=0;h<2;h++){
                            int i=4*p+2*j+h,k=2*P*p+2*(j==0?4:7)+h;
                            extra[l][2*j]+=a[i]*d[i];
                            extra[l][2*j+1]+=(a[i]*y[k]+d[i]*x[k])/2;
                        }
                    }
                    for(int o=0;o<x.length;o+=2*P)
                        for(int i=0;i<P;i++)for(int j=0;j<P;j++)
                            b[P*i+j]+=x[o+2*i]*y[o+2*j]+x[o+2*i+1]*y[o+2*j+1];
                }
            }
            validate();
            for(int m=0;m<2;m++)for(int l=0;l<lag.length;l++){
                out.append(L+","+id+","+half+","+(m+1)+","+.25*lag[l]);
                double[] b=sum[m][l];
                for(int i=0;i<P;i++)for(int j=i;j<P;j++)
                    out.append(","+(b[P*i+j]+b[P*j+i])/(6.*V*(count-lag[l])));
                if(id>=200)for(double val:extra[l])out.append(","+(m==1?val/(3.*V*(count-lag[l])):Double.NaN));
                out.append("\n");
            }
        }
        return out.toString();
    }
    public static void main(String[] args)throws Exception{
        boolean repeat=args.length>0,extra=repeat&&args[0].equals("extra");
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(Paths.get("data/phase268",extra?"extra.csv":repeat?"repeat.csv":"chains.csv")))){
            out.print("L,id,half,m,tau");
            for(int i=0;i<P;i++)for(int j=i;j<P;j++)out.print(",C"+i+j);
            if(extra)out.print(",plus,plusDensity,minus,minusDifference");
            out.println();
            for(int l:new int[]{6,8,12,16,24}){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<(extra?48:16);i++){
                    int id=i+(extra?200:repeat?100:0);
                    jobs.add(pool.submit(()->new Phase268(l,id).sample(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(l);
            }
        }finally{pool.shutdown();}
    }
}
