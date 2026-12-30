/** Pruebas deterministas del núcleo Java; no requiere JUnit. */
public final class TestAceptacion {
    private static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        var rng = new AceptacionCore.LCG(42);
        long[] estados = {1083814273L, 378494188L, 2479403867L, 955863294L};
        for (long estado : estados) {
            var u = rng.uniforme();
            check(u.estado() == estado, "Estado LCG");
            check(u.valor() == (estado + 0.5)/AceptacionCore.MODULO, "Uniforme LCG");
        }
        double[] mEsperado = {2, 3, 1.5};
        for (int j = 0; j < AceptacionCore.MODELOS.size(); j++) {
            var modelo = AceptacionCore.MODELOS.get(j);
            check(modelo.m() == mEsperado[j], "Constante M");
            for (int i = 0; i <= 1000; i++) {
                double x = i / 1000.0;
                check(modelo.f(x) <= modelo.m()*modelo.g(x) + 1e-14, "Envolvente");
                if (modelo.g(x) > 0)
                    check(Math.abs(modelo.probabilidad(x) -
                        modelo.f(x)/(modelo.m()*modelo.g(x))) < 1e-14, "Probabilidad");
            }
            double r = modelo.probabilidad(0.4);
            check(modelo.aceptar(0.4, r), "Criterio inclusivo");
            check(!modelo.aceptar(0.4, r + 0.01), "Criterio rechazo");
            var a = new AceptacionCore.LCG(42);
            var b = new AceptacionCore.LCG(42);
            for (int i = 1; i <= 100; i++)
                check(AceptacionCore.generar(modelo, a, i)
                      .equals(AceptacionCore.generar(modelo, b, i)), "Reproducibilidad");
        }
        check(AceptacionCore.MODELOS.get(2).candidato(0.25) == 0.5, "Transformada");
        boolean fallo = false;
        try { new AceptacionCore.LCG(-1); }
        catch (IllegalArgumentException e) { fallo = true; }
        check(fallo, "Validación semilla");
        fallo = false;
        try { new AceptacionCore.Modelo("invalido", 1, 2); }
        catch (IllegalArgumentException e) { fallo = true; }
        check(fallo, "Validación modelo");
        System.out.println("Pruebas de Java: 6 grupos de comprobaciones correctos.");
    }
}
