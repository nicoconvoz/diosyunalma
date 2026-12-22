from ensamble import *
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,FancyArrowPatch
bg='#071523';fg='#edf5fe';sub='#b0c4d9';mint='#64e1bf';gold='#ffcc74';blue='#75acf9';red='#ff967f'
plt.rcParams.update({'text.color':fg,'axes.facecolor':bg,'figure.facecolor':bg,'font.size':12,'xtick.color':sub,'ytick.color':sub,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#46617c'})
fig=plt.figure(figsize=(12,9))
def txt(x,y,s,size=12,c=fg,bold=False):
    fig.text(x,y,s,fontsize=size,color=c,weight='bold' if bold else 'normal')
txt(.055,.944,'DIOSYUNALMA     /     ÁTOMO IV                                           ENSAMBLE DE 427 MÁQUINAS',12,mint,True)
txt(.055,.878,'Qué devuelve el átomo al cerrar la vuelta',26,fg,True)
txt(.055,.832,'Simulación en dos cuadraturas · Un pulso recorre las piezas en orden creciente de primo.',13,sub)
ax=fig.add_axes([.055,.655,.89,.16]);ax.set_xlim(0,100);ax.set_ylim(0,13.5);ax.set_aspect('equal');ax.axis('off')
ax.annotate('',(99,3),(1,3),arrowprops=dict(arrowstyle='->',lw=2,color=blue))
for j,X in enumerate([14,28,42,56,84]):
    i=[0,1,2,3,-1][j]
    ax.add_patch(Circle((X,7),4,fc='#102e44',ec=mint,lw=1.6))
    ax.text(X,7,str(p[i]),ha='center',va='center',fontsize=11,weight='bold')
    ax.add_patch(FancyArrowPatch((X-1,11),(X+1,11),arrowstyle='-|>',mutation_scale=13,color=mint))
    ax.scatter([X],[3],s=38,color=gold,zorder=4)
ax.text(70,7,'· · ·',ha='center',color=sub,fontsize=23);ax.text(1,.4,'Entrada',fontsize=10,color=sub);ax.text(99,.4,'Salida',ha='right',fontsize=10,color=sub)
txt(.055,.606,'01    Energía del pulso a la salida',15,mint,True)
txt(.535,.606,'02    Al conectar salida con entrada',15,gold,True)
ax=fig.add_axes([.095,.355,.355,.202])
tt,energy=np.loadtxt('pulso128.csv',delimiter=',',skiprows=1).T
for j in [10,50,90]:
    q=tt[np.searchsorted(np.cumsum(energy),j/100)]
    ax.axvline(q,color='#355979',ls='--',lw=1)
    ax.text(q,1.05,str(j)+' %',fontsize=10,ha='center',color=sub)
ax.plot(tt,np.cumsum(energy),color=mint,lw=2);ax.set_xlim(2900,2950);ax.set_ylim(0,1.18);ax.set_yticks([0,.5,1],['0 %','50 %','100 %']);ax.set_xlabel('Tiempo del modelo',color=sub)
txt(.535,.538,'Modos en el intervalo (10, 80]',12,sub)
for i,(label,val,col) in enumerate([('Objetivo','21',mint),('Giros originales','32.611',fg),('Giros compensados','32.610',fg),('Cota inferior para giros fijos','30.486',gold)]):
    txt(.535,.486-.049*i,label,11.5,sub);fig.text(.93,.486-.049*i,val,ha='right',color=col,size=16,weight='bold')
txt(.055,.23,'03    Qué aprendimos',15,mint,True)
txt(.055,.18,'La energía se conserva al incluir la salida. El retardo separa los ecos de cada pieza.',13)
txt(.055,.136,'El circuito cerrado acumula demasiada fase y produce miles de modos adicionales.',13)
txt(.055,.092,'Cambiar sólo los giros no alcanza. Hay que revisar los tiempos de recorrido o la conexión.',13,gold)
txt(.055,.035,'Nico Astorga · Idea y modelo local      /      Yui (ChatGPT) · Derivación y simulación      /      Unidades adimensionales',10,sub)
plt.savefig('Atomo-IV.png',dpi=160)
