import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.io.*;

/** Stationary paths, rate one per oriented proposal. */
public class Phase266 extends Phase265 {
    static final int[] lag={0,1,2,4,8,16,32,64,128};
    final int[] probes;
    Phase266(int l,int id){
        super(l,6000000+id);
        probes=l==24?new int[]{0,3,5,7,8}:new int[]{0,3,5};
    }
    void quarter(){
        double t=0;
        while((t-=Math.log1p(-rng.nextDouble()))<1.5*V)move();
    }
    // Per momentum: D, phase-aligned transverse sine, longitudinal sine.
    double[][] frame(){
        record();
        double[] d=new double[36];measure(d);
        double[][] v=new double[2*probes.length][48];
        for(int p=0;p<probes.length;p++)for(int m=1;m<=2;m++){
            double[] z=v[2*p+m-1];
            int h=probes[p];
            System.arraycopy(d,12*(m-1),z,0,12);
            for(int a=0;a<3;a++)for(int j=0;j<3;j++){
                boolean lon=a==(j+2)%3;
                int b=4*a+(a==j?0:2);
                for(int q=0;q<2;q++){
                    double[] bin=q==0?bi[h]:br[h];
                    double r=0,s=0;
                    for(int x=0;x<L;x++){
                        double val=bin[(3*a+j)*L+x];
                        int k=2*(m*x%L);
                        r+=val*trig[k];s+=val*trig[k+1];
                    }
                    if(lon){z[36+6*q+2*a]=r;z[37+6*q+2*a]=s;}
                    else{
                        double angle=Math.PI*m/L;
                        double c=Math.sin(angle)*(a==j?1:-1),u=Math.cos(angle)*(a==j?1:-1);
                        z[12+12*q+b]=c*r+u*s;
                        z[13+12*q+b]=c*s-u*r;
                    }
                }
            }
        }
        return v;
    }
    static double dot(double[] a,double[] b,int i,int j,int count){
        double s=0;
        for(int k=0;k<count;k++)s+=a[i+k]*b[j+k];
        return s;
    }
    String sample(int id){
        int count=L<=8?4096:L==12?2048:L==16?1536:1024;
        for(int i=0;i<512*6*V;i++)move();
        StringBuilder out=new StringBuilder();
        for(int half=0;half<2;half++){
            double[][][] history=new double[129][][];
            double[][][] sums=new double[2*probes.length][lag.length][4];
            for(int t=0;t<count;t++){
                quarter();
                double[][] now=history[t%129]=frame();
                for(int l=0;l<lag.length&&lag[l]<=t;l++){
                    double[][] old=history[(t-lag[l])%129];
                    for(int p=0;p<now.length;p++){
                        double[] a=old[p],b=now[p],s=sums[p][l];
                        s[0]+=dot(a,b,0,0,12);
                        s[1]+=dot(a,b,12,12,24);
                        s[2]+=2*dot(a,b,36,36,12);
                        s[3]+=(dot(a,b,0,12,12)+dot(b,a,0,12,12))/2;
                    }
                }
            }
            validate();
            for(int p=0;p<sums.length;p++)for(int l=0;l<lag.length;l++){
                out.append(L+","+id+","+half+","+probes[p/2]+","+(1+p%2)+","+lag[l]*.25);
                for(double s:sums[p][l])out.append(","+s/(6.*V*(count-lag[l])));
                out.append("\n");
            }
        }
        return out.toString();
    }
    public static void main(String[] args)throws Exception{
        ExecutorService pool=Executors.newFixedThreadPool(16);
        String name=args.length==0?"chains":args[0];
        boolean extra=name.equals("extra");
        int offset=extra?200:name.equals("repeat")?100:0;
        if(offset==0&&!name.equals("chains"))throw new IllegalArgumentException();
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(Paths.get("data/phase266",name+".csv")))){
            out.println("L,id,half,probe,m,tau,D,T,BLong,mixed");
            for(int l:new int[]{6,8,12,16,24}){
                List<Future<String>> jobs=new ArrayList<>();
                if(extra&&(l==8||l==16))continue;
                for(int i=0;i<(extra?48:16);i++){
                    int id=i+offset;
                    jobs.add(pool.submit(()->new Phase266(l,id).sample(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                out.flush();System.out.println(l);
            }
            if(out.checkError())throw new IOException();
        }finally{pool.shutdown();}
    }
}
