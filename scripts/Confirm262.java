import java.nio.file.*;
import java.util.concurrent.*;
import java.util.*;
import java.io.*;

public class Confirm262 extends Phase262 {
    Confirm262(int id,double z){super(8,0,1000000+id+(z==0?0:100),z,true);}
    String collect(int id){
        evolve(384*edges.length/2,true);
        StringBuilder out=new StringBuilder();
        for(int i=0;i<512;i++){
            evolve(16*edges.length/2,true);
            int[] init=f.clone();int start=n;
            double w=evolve(events(6),false);
            double[] obs=new double[3];
            for(int j=-2;j<=2;j++){
                if(j>-2)w+=evolve(events(1),false);
                double[] m=new double[36];measure(m);
                if(j<=0)modes[-j]=m;
                if(j>=0)for(int k=0;k<12;k++)obs[j]+=m[k]*modes[j][k]/(6*V);
            }
            w+=evolve(events(6),false)+b*(n-start);
            check();
            out.append(z+","+id+","+i+","+w+","+obs[0]+","+obs[1]+","+obs[2]+"\n");
            System.arraycopy(init,0,f,0,f.length); n=start;
        }
        return out.toString();
    }
    public static void main(String[] args)throws Exception{
        Path path=Paths.get("data","phase262");
        Files.createDirectories(path);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(path.resolve("confirm.csv")))){
            out.println("z,id,rep,logw,C0,C2,C4");
            for(double z:new double[]{0,.025}){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<32;i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Confirm262(id,z).collect(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(z);
            }
        }finally{pool.shutdown();}
    }
}
