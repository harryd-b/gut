import java.nio.file.*;
import java.util.concurrent.*;
import java.util.*;
import java.io.*;

public class Static262 {
    public static void main(String[] args)throws Exception{
        Path dir=Paths.get("data","phase262");
        Files.createDirectories(dir);
        ExecutorService pool=Executors.newFixedThreadPool(16);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(dir.resolve("static.csv")))){
            out.println("L,id,sweeps,d,mass,total");
            for(int L:new int[]{6,8,10,12}){
                List<Future<String>> jobs=new ArrayList<>();
                for(int i=0;i<32;i++){
                    int id=i;
                    jobs.add(pool.submit(()->new Pair261(L,id,2000000,30000000).collect(id)));
                }
                for(Future<String> j:jobs)out.print(j.get());
                if(out.checkError())throw new IOException();
                System.out.println(L);
            }
        }finally{pool.shutdown();}
    }
}
