import java.util.*;
import java.util.concurrent.*;
import java.io.*;
import java.nio.file.*;

public class Phase256 {
    static boolean extra;
    static String run(int L,int a,int chain,boolean vacuum,long steps){
        int V=L*L*L;
        long seed=(extra?356000000L:256000000L)+100000*L+10000*a+(vacuum?1000:0)+chain;
        SplittableRandom rng=new SplittableRandom(seed);
        int[] next=new int[6*V],link=new int[6*V],orbit=new int[V],flow=new int[3*V],total=new int[3];
        TreeSet<Integer> keys=new TreeSet<>();
        for(int i=0;i<V;i++){
            int[] r=new int[3];
            for(int j=0,stride=1;j<3;j++,stride*=L){
                int m=(i/stride)%L;
                int up=i+stride*(m==L-1?1-L:1),down=i+stride*(m==0?L-1:-1);
                int k=6*i+2*j;
                next[k]=up;next[k+1]=down;
                link[k]=3*i+j;link[k+1]=3*down+j;
                r[j]=Math.min(m,L-m);
            }
            Arrays.sort(r);
            orbit[i]=(r[0]*32+r[1])*32+r[2];
            keys.add(orbit[i]);
        }
        StringBuilder result=new StringBuilder();
        int head=0;
        int den=a==1?6:2;
        long[] hist=new long[keys.last()+1];
        for(int part=-1;part<2;part++){
            Arrays.fill(hist,0);
            long hits=0,wind=0,wx=0,wy=0,wz=0,accepted=0;
            long count=part<0?steps/8:steps/2;
            for(long t=0;t<count;t++){
                int dir=rng.nextInt(6),idx=6*head+dir,edge=link[idx],s=1-2*(dir&1),f=flow[edge];
                if(f==-s || (f==0 && rng.nextInt(den)==0)){
                    flow[edge]+=s;
                    total[dir/2]+=s;
                    head=next[idx];
                    accepted++;
                }
                if(!vacuum) hist[orbit[head]]++;
                if(head==0){
                    hits++;
                    if(vacuum){
                        int x=total[0]/L,y=total[1]/L,z=total[2]/L;
                        wx+=x;wy+=y;wz+=z;
                        wind+=x*x+y*y+z*z;
                    }
                }
            }
            int[] div=new int[V];
            for(int i=0;i<3*V;i++){div[i/3]+=flow[i];div[next[2*i]]-=flow[i];}
            div[0]--;div[head]++;
            for(int d:div) if(d!=0)throw new AssertionError();
            if(part<0)continue;
            String line=L+","+a+","+chain+","+seed+","+part+","+count+","+accepted+","+hits;
            if(vacuum)result.append(line+","+wx+","+wy+","+wz+","+wind+"\n");
            else for(int k:keys)result.append(line+","+(k/1024)+","+((k/32)%32)+","+(k%32)+","+hist[k]+"\n");
        }
        return result.toString();
    }
    public static void main(String[] args)throws Exception{
        extra=args.length>0;
        int chains=extra?24:12;
        Path path=Paths.get("data","phase256",extra?"extension":"");
        Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try{
            for(boolean vac:new boolean[]{true,false}){
                try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve(vac?"vacuum.csv":"visits.csv")))){
                    out.println("L,a,chain,seed,part,steps,accepted,hits,"+(vac?"wx,wy,wz,wind2":"x,y,z,visits"));
                    for(int L:new int[]{2,8,12,16,24})for(int a:new int[]{1,2}){
                        if(extra && (L<16 || a==1))continue;
                        long steps=extra?(vac?120000000L:(L==16?360000000L:720000000L)):L==2?2000000L:a==1?12000000L: (vac?60000000L:120000000L);
                        List<Future<String>> jobs=new ArrayList<>();
                        for(int i=0;i<chains;i++){
                            int id=i;
                            jobs.add(pool.submit(()->run(L,a,id,vac,steps)));
                        }
                        for(Future<String> job:jobs)out.print(job.get());
                        out.flush();
                        if(out.checkError())throw new IOException();
                        System.out.println((vac?"vacuum ":"pairs ")+L+" "+a);
                    }
                }
            }
        }finally{pool.shutdown();}
    }
}
