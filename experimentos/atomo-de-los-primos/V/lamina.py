import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
def leer(nombre):
    return np.loadtxt(nombre+'.csv',delimiter=',',skiprows=1).T
fondo='#091728'; oro='#ffcc70'; agua='#54e3ca'; claro='#eff6ff'; gris='#b4c8dd'
plt.rcParams.update({'figure.facecolor':fondo,'axes.facecolor':fondo,'text.color':claro,'axes.labelcolor':gris,'xtick.color':gris,'ytick.color':gris,'font.size':11,'axes.spines.right':False,'axes.spines.top':False,'axes.spines.left':False,'axes.edgecolor':'#485c76'})
fig=plt.figure(figsize=(12,7))
def texto(x,y,s,t=12,c=claro):
    fig.text(x,y,s,fontsize=t,color=c,weight='bold' if t>=15 else 'normal')
texto(.061,.93,'DIOSYUNALMA    /    ÁTOMO V                                         SIMULACIÓN   ·   427 PIEZAS   ·   UN PULSO',12,agua)
texto(.06,.837,'¿Cuántas veces pasa la misma energía?',26)
texto(.06,.776,'En cada cruce, el pulso se divide en dos mitades de igual energía y vuelve a reunirse en fase.',13,gris)
for j in range(2):
    x=.06+.485*j
    ax=fig.add_axes([x+.027,.282,.37,.32])
    t,E,F,S,C,G,err,R=leer(['sincronizadas32','extraccion16'][j])
    ax.set_xlim(0,10.5);ax.set_xticks(range(0,11,2));ax.set_xlabel('Vueltas nominales',labelpad=7)
    ax.grid(axis='y',color='#263c53');ax.set_axisbelow(True)
    ax.plot(t,E,color=agua,lw=2.7);ax.plot(t,C if j else F,color=oro,lw=2.4)
    ax.set_ylim(-.03,1.07 if j else 10.6)
    texto(x,.674,['Circuito sin extracción','Al retirar el 10 % en cada cruce'][j],16)
    texto(x,.15,['10,0003 acumuladas en el contador','0,6513 unidades extraídas'][j],14,oro)
    texto(x,.10,['1 unidad dentro del circuito','0,3487 unidades dentro del circuito'][j],14,agua)
texto(.06,.037,'Energía inicial normalizada a 1. Cada vuelta nominal dura la suma de los retardos y un paso de retorno.',10,gris)
plt.savefig('Atomo-V.png',dpi=160)
