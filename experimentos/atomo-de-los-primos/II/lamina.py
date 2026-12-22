from circuito import *
import matplotlib.pyplot as plt
bg='#081626';fg='#eef6ff';sub='#b1c6da';mint='#62e3c2';gold='#ffcb75'
plt.rcParams.update({'text.color':fg,'axes.facecolor':bg,'figure.facecolor':bg,'font.size':12,'xtick.color':sub,'ytick.color':sub,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#46617c'})
fig=plt.figure(figsize=(12,7.4))
fig.text(.06,.94,'ÁTOMO  II     /     LABORATORIO DIOSYUNALMA                                      SIMULACIÓN ELÉCTRICA',color=mint,weight='bold')
fig.text(.06,.85,'El murciélago escucha desde una punta',fontsize=26,weight='bold')
fig.text(.06,.79,'21 nodos · pérdidas altas (Q nominal de 25 a 7 kHz) · ruido blanco independiente entre pulsos',color=sub)
ax=fig.add_axes([.07,.60,.86,.11])
for i in range(21):
    if i<20:ax.plot([i,i+1],[0,0],lw=1+g[i]/5,c='#5288ad')
    ax.scatter(i,0,s=230 if i==0 else 105,c=gold if i==0 else mint,zorder=3)
    if i in [0,6,11,17,20]:ax.text(i,-.6,str(i+1),ha='center',color=sub)
ax.text(0,.56,'Pulso y lectura',color=gold);ax.text(20,.56,'Extremo final',ha='right',color=mint)
ax.set(xlim=(-.3,20.3),ylim=(-1,1));ax.axis('off')
d=np.loadtxt('repeticiones.csv',skiprows=1,delimiter=',')
z=np.loadtxt('adaptativo.csv',skiprows=1,delimiter=',')
x=z[np.r_[np.diff(z[:,0])>0,True]]
for i,(v,labels,title,subtitle,color) in enumerate([
([np.median(d[d[:,1]==m,2]) for m in np.unique(d[:,1])],['1','4','16','64','256'],'Pulsos fijos','Mediana de modos detectados en 100 circuitos',gold),
(np.unique(x[:,1],return_counts=True)[1],['256','512','1024','2048'],'Escucha adaptativa','Circuitos que terminaron en cada etapa, de otros 100',mint)]):
    left=.06+.475*i
    fig.text(left,.52,title,weight='bold',fontsize=18)
    fig.text(left,.478,subtitle,fontsize=10.5,color=sub)
    ax=fig.add_axes([left,.21,.395,.215])
    ax.bar(labels,v,color=color,width=.55)
    for j,h in enumerate(v):ax.text(j,h+max(v)*.035,str(int(h)),ha='center',weight='bold')
    ax.set_ylim(0,max(v)*1.23);ax.set_yticks([]);ax.set_xlabel('Pulsos acumulados',color=sub,labelpad=7);ax.tick_params(length=0,pad=6)
fig.text(.06,.065,'Lectura adaptativa   /   100 de 100 circuitos dentro de ±0,25 % en las 21 frecuencias · promedio de 576 pulsos',color=mint,fontsize=12,weight='bold')
plt.savefig('Atomo-II.png',dpi=145)
