"""Ejecuta el experimento y exporta los resultados de Python."""
import argparse
import csv
from pathlib import Path
from transformada_core import (generar_uniformes, transformada_inversa,
    calcular_media, calcular_varianza, error_porcentual)

TASAS = (0.5, 1.0, 2.0)
CAMPOS = ['distribucion','lambda','n','media_teorica','media_experimental',
          'varianza_teorica','varianza_experimental','error_media_pct','error_varianza_pct']


def estadisticas(nombre, tasa, datos, mt, vt):
    m, v = calcular_media(datos), calcular_varianza(datos)
    return [nombre, tasa, len(datos), mt, m, vt, v,
            error_porcentual(m, mt), error_porcentual(v, vt)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=10000)
    parser.add_argument('--semilla', type=int, default=42)
    parser.add_argument('--salida', type=Path, default=Path(__file__).resolve().parents[1]/'resultados'/'python')
    args = parser.parse_args()
    u = generar_uniformes(args.n, args.semilla)
    muestras = [[transformada_inversa(v, tasa) for v in u] for tasa in TASAS]
    args.salida.mkdir(parents=True, exist_ok=True)
    with (args.salida/'muestras.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['indice','u','x_0_5','x_1_0','x_2_0'])
        w.writerows((i, v, *xs) for i,(v,*xs) in enumerate(zip(u,*muestras),1))
    filas = [estadisticas('uniforme','',u,0.5,1/12)]
    filas += [estadisticas('exponencial',t,x,1/t,1/t**2) for t,x in zip(TASAS,muestras)]
    with (args.salida/'estadisticas.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(CAMPOS); w.writerows(filas)
    print(f'PYTHON | N={args.n} | semilla={args.semilla}')
    print('Primeros 10 valores exponenciales (lambda=0.5):')
    print(' '.join(f'{x:.6f}' for x in muestras[0][:10]))
    print(f'Cantidad generada por distribucion: {len(u)}')
    for nombre,tasa,n,mt,m,vt,v,em,ev in filas:
        print(f'{nombre} {tasa}: media={m:.8f} (teorica {mt:.8f}), varianza={v:.8f} (teorica {vt:.8f}), errores={em:.4f}% / {ev:.4f}%')

if __name__ == '__main__':
    main()
