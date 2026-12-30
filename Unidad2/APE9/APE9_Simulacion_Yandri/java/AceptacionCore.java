import java.util.List;

/** Núcleo del método de aceptación-rechazo. */
public final class AceptacionCore {
    public static final long MODULO = 1L << 32;
    public static final long A = 1664525L;
    public static final long C = 1013904223L;
    public static final long SEMILLA = 42L;
    public static final int[] TAMANOS = {1000, 5000, 10000};

    private AceptacionCore() {}

    public record Uniforme(long estado, double valor) {}
    public static final class LCG {
        private long estado;

        public LCG(long semilla) {
            if (semilla < 0 || semilla >= MODULO) {
                throw new IllegalArgumentException("Semilla fuera del intervalo de 32 bits.");
            }
            estado = semilla;
        }

        public Uniforme uniforme() {
            estado = (A * estado + C) % MODULO;
            return new Uniforme(estado, (estado + 0.5) / MODULO);
        }
    }

    public record Modelo(String nombre, int objetivo, int propuesta) {
        public Modelo {
            if (objetivo < propuesta || propuesta < 1)
                throw new IllegalArgumentException("Se requiere objetivo >= propuesta >= 1.");
        }
        public double m() { return (double) objetivo / propuesta; }
        public double eficienciaTeorica() { return 1.0 / m(); }
        public double f(double x) {
            return x >= 0 && x <= 1 ? objetivo * Math.pow(x, objetivo - 1) : 0.0;
        }
        public double g(double x) {
            return x >= 0 && x <= 1 ? propuesta * Math.pow(x, propuesta - 1) : 0.0;
        }
        public double candidato(double v) {
            if (!(v > 0 && v < 1)) throw new IllegalArgumentException("V fuera de (0,1).");
            return switch (propuesta) {
                case 1 -> v;
                case 2 -> Math.sqrt(v);
                default -> Math.pow(v, 1.0 / propuesta);
            };
        }
        public double probabilidad(double x) {
            if (!(x >= 0 && x <= 1)) throw new IllegalArgumentException("X fuera de [0,1].");
            // R = f/(M*g) = x^(k-l).
            return switch (objetivo - propuesta) {
                case 0 -> 1.0;
                case 1 -> x;
                case 2 -> x*x;
                default -> Math.pow(x, objetivo - propuesta);
            };
        }
        public boolean aceptar(double x, double u) {
            if (!(u >= 0 && u <= 1)) throw new IllegalArgumentException("U fuera de [0,1].");
            return u <= probabilidad(x);
        }
    }

    public static final List<Modelo> MODELOS = List.of(
        new Modelo("principal", 2, 1),
        new Modelo("complementario", 3, 1),
        new Modelo("propuesta_mejorada", 3, 2)
    );

    public record Candidato(int indice, long estadoX, long estadoU, double x,
                           double u, double probabilidad, boolean aceptado) {}

    public static Candidato generar(Modelo modelo, LCG rng, int indice) {
        Uniforme v = rng.uniforme();
        Uniforme u = rng.uniforme();
        double x = modelo.candidato(v.valor());
        double r = modelo.probabilidad(x);
        return new Candidato(indice, v.estado(), u.estado(), x, u.valor(), r,
                             modelo.aceptar(x, u.valor()));
    }
}
