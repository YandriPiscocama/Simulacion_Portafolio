"""Visualizacion de las muestras verificadas (Python y Java equivalentes)."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent

def main():
    d=pd.read_csv(ROOT/'resultados/python/muestras.csv')
    salida=ROOT/'graficas'; salida.mkdir(exist_ok=True)
    fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
    ax.hist(d.u,bins=20,range=(0,1),density=True,alpha=.65,label='Muestra experimental')
    ax.hlines(1,0,1,linestyles='--',label='Densidad teórica U(0,1)')
    ax.set(title='Distribución uniforme',xlabel='U',ylabel='Densidad'); ax.legend()
    fig.savefig(salida/'uniforme.png',dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
    t=.5; x=np.linspace(0,d.x_0_5.max(),400)
    ax.hist(d.x_0_5,bins=40,density=True,alpha=.65,label='Muestra experimental')
    ax.plot(x,t*np.exp(-t*x),label='Densidad teórica λ = 0,5')
    ax.set(title='Transformada inversa: distribución exponencial',xlabel='X',ylabel='Densidad'); ax.legend()
    fig.savefig(salida/'exponencial_teorica.png',dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
    bins=np.linspace(0,d.x_0_5.max(),65)
    for col,t in [('x_0_5',.5),('x_1_0',1),('x_2_0',2)]:
        ax.hist(d[col],bins=bins,density=True,histtype='step',linewidth=1.8,label=f'λ = {t:g}')
    ax.set(title='Comparación de distribuciones exponenciales',xlabel='X',ylabel='Densidad'); ax.legend()
    fig.savefig(salida/'comparacion_lambda.png',dpi=160); plt.close(fig)
    print('Tres graficas generadas en graficas/')
if __name__=='__main__': main()
