/** Nucleo matematico, sin entrada/salida. */
final class TransformadaCore {
    static final long A=1664525L, C=1013904223L, M=4294967296L;
    private TransformadaCore() {}
    static double[] generarUniformes(int n, long semilla) {
        if (n <= 0) throw new IllegalArgumentException("N debe ser positivo");
        long estado = Math.floorMod(semilla, M);
        double[] u = new double[n];
        for (int i=0; i<n; i++) {
            estado = (A * estado + C) % M;
            u[i] = (estado + 0.5) / M;
        }
        return u;
    }
    static double transformadaInversa(double u, double tasa) {
        if (!Double.isFinite(tasa) || tasa <= 0) throw new IllegalArgumentException("lambda debe ser finito y positivo");
        if (!(u > 0 && u < 1)) throw new IllegalArgumentException("U debe pertenecer a (0,1)");
        return -Math.log1p(-u) / tasa;
    }
    static double calcularMedia(double[] datos) {
        double suma=0; for(double x:datos) suma+=x; return suma/datos.length;
    }
    static double calcularVarianza(double[] datos) {
        double m=calcularMedia(datos), suma=0;
        for(double x:datos) { double d=x-m; suma+=d*d; }
        return suma/datos.length;
    }
    static double errorPorcentual(double experimental, double teorico) {
        return Math.abs(experimental-teorico)/Math.abs(teorico)*100;
    }
}
