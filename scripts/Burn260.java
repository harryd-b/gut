import java.nio.file.*;
import java.util.concurrent.*;
import java.util.*;
import java.io.*;

public class Burn260 extends Phase260 {
    Burn260(int L,int id){super(L,0,id);}
    String record(int id){
        StringBuilder out=new StringBuilder();
        for(int t=1;t<=1024;t++){
            for(int j=0;j<6*V;j++)move();
            if(t>512 && t%16==0){
                check();
                double[] a=new double[36]; measure(a);
                double s=0;
                for(int b=0;b<12;b++)s+=a[b]*a[b];
                out.append(L+","+id+","+t+","+(1.*n/V)+","+s/(6*V)+"\n");
            }
        }
        return out.toString();
    }
    public static void main(String[] args)throws Exception{
        ExecutorService pool=Executors.newFixedThreadPool(16);
        Files.createDirectories(Paths.get("data","phase260"));
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(Paths.get("data","phase260","burn.csv")))){
            out.println("L,id,t,density,power");
            for(int L:new int[]{16,24,32}){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<16;i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Burn260(L,id).record(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(L);
            }
        }finally{pool.shutdown();}
    }
}
