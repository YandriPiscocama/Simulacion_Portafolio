import java.io.*;
import java.nio.file.*;
import java.util.Locale;

/** Ejecuta el experimento y exporta los resultados de Java. */
public final class Main {
    static final double[] TASAS={0.5,1.0,2.0};
    static void estadisticas(PrintWriter out,String nombre,String tasa,double[] datos,double mt,double vt) {
        double m=TransformadaCore.calcularMedia(datos), v=TransformadaCore.calcularVarianza(datos);
        double em=TransformadaCore.errorPorcentual(m,mt), ev=TransformadaCore.errorPorcentual(v,vt);
        out.println(nombre+","+tasa+","+datos.length+","+mt+","+m+","+vt+","+v+","+em+","+ev);
        System.out.printf(Locale.ROOT,"%s %s: media=%.8f (teorica %.8f), varianza=%.8f (teorica %.8f), errores=%.4f%% / %.4f%%%n",nombre,tasa,m,mt,v,vt,em,ev);
    }
    public static void main(String[] args) throws IOException {
        int n=args.length>0 ? Integer.parseInt(args[0]):10000;
        long semilla=args.length>1 ? Long.parseLong(args[1]):42L;
        Path salida=Paths.get(args.length>2 ? args[2]:"resultados/java");
        double[] u=TransformadaCore.generarUniformes(n,semilla);
        double[][] x=new double[TASAS.length][n];
        for(int j=0;j<TASAS.length;j++) for(int i=0;i<n;i++) x[j][i]=TransformadaCore.transformadaInversa(u[i],TASAS[j]);
        Files.createDirectories(salida);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(salida.resolve("muestras.csv")))) {
            out.println("indice,u,x_0_5,x_1_0,x_2_0");
            for(int i=0;i<n;i++) out.println((i+1)+","+u[i]+","+x[0][i]+","+x[1][i]+","+x[2][i]);
        }
        System.out.println("JAVA | N="+n+" | semilla="+semilla);
        System.out.println("Primeros 10 valores exponenciales (lambda=0.5):");
        for(int i=0;i<Math.min(10,n);i++) System.out.printf(Locale.ROOT,"%.6f ",x[0][i]);
        System.out.println("\nCantidad generada por distribucion: "+n);
        try(PrintWriter out=new PrintWriter(Files.newBufferedWriter(salida.resolve("estadisticas.csv")))) {
            out.println("distribucion,lambda,n,media_teorica,media_experimental,varianza_teorica,varianza_experimental,error_media_pct,error_varianza_pct");
            estadisticas(out,"uniforme","",u,0.5,1.0/12);
            for(int j=0;j<TASAS.length;j++) { double t=TASAS[j]; estadisticas(out,"exponencial",Double.toString(t),x[j],1/t,1/(t*t)); }
        }
    }
}
