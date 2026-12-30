import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;

/** Ejecuta los nueve escenarios en Java y exporta los candidatos. */
public final class Main {
    private Main() {}

    public static void main(String[] args) throws IOException {
        if (args.length != 2) {
            System.err.println("Uso: java Main <directorio_salida> <semilla>");
            System.exit(2);
        }
        Path salida = Path.of(args[0]);
        long semilla = Long.parseLong(args[1]);
        Files.createDirectories(salida);
        System.out.println("JAVA | Semilla = " + semilla);
        for (var modelo : AceptacionCore.MODELOS) {
            for (int n : AceptacionCore.TAMANOS) {
                var rng = new AceptacionCore.LCG(semilla);
                Path archivo = salida.resolve(modelo.nombre() + "_" + n + ".csv");
                int aceptados = 0;
                try (BufferedWriter writer = Files.newBufferedWriter(archivo, StandardCharsets.UTF_8)) {
                    writer.write("indice,estado_x,estado_u,x,u,probabilidad,aceptado\n");
                    for (int i = 1; i <= n; i++) {
                        var c = AceptacionCore.generar(modelo, rng, i);
                        int a = c.aceptado() ? 1 : 0;
                        writer.write(c.indice() + "," + c.estadoX() + "," + c.estadoU() + ","
                                     + c.x() + "," + c.u() + "," + c.probabilidad() + "," + a + "\n");
                        aceptados += a;
                    }
                }
                System.out.printf(Locale.ROOT, "%-21s N=%5d A=%5d R=%5d E=%6.2f%%%n",
                                  modelo.nombre(), n, aceptados, n-aceptados, 100.0*aceptados/n);
            }
        }
    }
}
