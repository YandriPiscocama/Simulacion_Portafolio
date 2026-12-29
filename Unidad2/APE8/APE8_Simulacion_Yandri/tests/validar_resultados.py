"""Verifica cada fila, las formulas y las estadisticas; produce tabla docente."""
from pathlib import Path
import csv
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]

def leer_muestras(path):
    # float() convierte los decimales CSV a double sin depender de las
    # opciones de precisión del analizador de Pandas (obsoletas desde v3).
    with path.open(encoding='utf-8', newline='') as f:
        lector = csv.DictReader(f)
        columnas = lector.fieldnames
        datos = [{k: (int(v) if k == 'indice' else float(v)) for k, v in fila.items()}
                 for fila in lector]
    return pd.DataFrame(datos, columns=columnas)


def main():
    base=ROOT/'resultados'
    p,j=[leer_muestras(base/l/'muestras.csv') for l in ('python','java')]
    assert list(p.columns)==list(j.columns)==['indice','u','x_0_5','x_1_0','x_2_0']
    assert len(p)==len(j)==10000
    np.testing.assert_array_equal(p.indice,np.arange(1,10001))
    np.testing.assert_array_equal(p.indice,j.indice)
    np.testing.assert_array_equal(p.u,j.u)
    assert np.all((p.u>0)&(p.u<1))
    for col,t in [('x_0_5',.5),('x_1_0',1),('x_2_0',2)]:
        np.testing.assert_allclose(p[col],j[col],rtol=1e-12,atol=1e-12)
        np.testing.assert_allclose(p[col],-np.log1p(-p.u)/t,rtol=1e-12,atol=1e-12)
        assert np.all(p[col]>=0)
    a,b=[pd.read_csv(base/l/'estadisticas.csv') for l in ('python','java')]
    for s,d in [(a,p),(b,j)]:
        assert len(s)==4
        for i,col in enumerate(p.columns[1:]):
            row=s.iloc[i]; mt,vt=(.5,1/12) if i==0 else (1/row['lambda'],1/row['lambda']**2)
            m,v=d[col].mean(),d[col].var(ddof=0)
            np.testing.assert_allclose([row.media_teorica,row.varianza_teorica,row.media_experimental,row.varianza_experimental,row.error_media_pct,row.error_varianza_pct],[mt,vt,m,v,abs(m-mt)/mt*100,abs(v-vt)/vt*100],rtol=1e-10,atol=1e-10)
    np.testing.assert_allclose(a.iloc[:,2:].to_numpy(float),b.iloc[:,2:].to_numpy(float),rtol=1e-10,atol=1e-10)
    cols=['lambda','media_teorica','media_experimental','varianza_teorica','varianza_experimental']
    a.iloc[1:][cols].to_csv(base/'tabla_docente.csv',index=False)
    a.iloc[1:][['lambda','error_media_pct','error_varianza_pct']].to_csv(base/'errores_porcentuales.csv',index=False)
    pd.DataFrame({'variable':p.columns[1:],'diferencia_maxima':[float(np.max(np.abs(p[c]-j[c]))) for c in p.columns[1:]]}).to_csv(base/'comparacion_lenguajes.csv',index=False)
    print('\nVALIDACION CORRECTA: 10000 uniformes identicos; 30000 exponenciales equivalentes.')
    print(a.iloc[1:][cols].to_string(index=False))
if __name__=='__main__': main()
