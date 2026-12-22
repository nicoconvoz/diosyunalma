from circuito import *
# Se conoce la cantidad de nodos del diseño. El lector no recibe las notas.
rng=np.random.default_rng(2314)
with open('adaptativo.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['ensayo','pulsos','modos','aceptado','error_lectura_pct','error_total_pct'])
    for j in range(100):
        y,z=pulso(*fabricar(25,.001,rng))
        ant=np.empty(0); suma=np.zeros(N); total=0
        for m in (64,128,256,512,1024,2048):
            # Suma de m-total ruidos gaussianos independientes
            suma+=rng.normal(0,ruido*np.sqrt(m-total),N)
            total=m
            p=lapiz(y+suma/m)
            ok=len(p)==n and error(p,ant)<=.10
            w.writerow([j,m,len(p),int(ok),error(p,z),error(p,obj)])
            if ok:break
            ant=p
d=np.loadtxt('adaptativo.csv',skiprows=1,delimiter=',')
x=d[np.r_[np.diff(d[:,0])>0,True]]
print('pulsos',np.unique(x[:,1],return_counts=True),np.mean(x[:,1]))
print('aceptados y correctos',sum(x[:,3]),sum((x[:,3]==1)&(x[:,4]<=.25)),sum((x[:,3]==1)&(x[:,5]<=.25)))
