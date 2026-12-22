// g++ -std=c++17 -O3 costura.cpp -o costura && ./costura
#include <algorithm>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <sstream>
#include <vector>
using namespace std;
using Z=complex<double>;
struct Nodo{double r,k;Z z;int cursor=0;vector<Z> cola;};
void prueba(int res,string nombre,double phi,double toma,double ganancia){
 ifstream archivo("piezas.csv");string s;getline(archivo,s);vector<Nodo> red;
 int vuelta=1;
 while(getline(archivo,s)){
  replace(s.begin(),s.end(),',',' ');istringstream fila(s);double p,a,l,ang,r,k;
  if(!(fila>>p>>a>>l>>ang>>r>>k))abort();
  int d=lround(res*l);vuelta+=d;
  red.push_back({r,k,polar(1.,ang),0,vector<Z>(d)});
 }
 if(red.size()!=427)abort();
 ofstream datos(nombre+to_string(res)+".csv");
 datos<<"vueltas_nominales,energia_dentro,flujo_acumulado,puerto_secundario,extraida,agregada,error_balance,retorno_al_pulso\n"<<setprecision(16);
 Z puente=1; // el único pulso inicial ocupa el enlace de retorno de una muestra
 double flujo=0,lateral=0,carga=0,fuente=0,peor=0,autocorr=0;
 const Z fase=polar(1.,phi);const double h=sqrt(.5);
 int ultimo=10*vuelta+vuelta/2;
 for(int j=0;j<=ultimo;j++){
  if(j%vuelta==0 || j%512==0 || j==ultimo){
   double E=norm(puente);
   for(auto &n:red)for(auto x:n.cola)E+=norm(x);
   double error=abs(E+lateral+carga-1-fuente);
   peor=max(peor,error);
   datos<<double(j)/vuelta<<","<<E<<","<<flujo<<","<<lateral<<","<<carga<<","<<fuente<<","<<error<<","<<norm(puente)<<"\n";
   if(j==ultimo)cout<<nombre<<" "<<res<<" E "<<E<<" cruce "<<flujo<<" secundario "<<lateral<<" carga "<<carga<<" fuente "<<fuente<<" errMax "<<peor<<" retornoMax "<<autocorr<<endl;
   if(error>1e-9*max(1.,E+fuente))abort();
  }
  if(j==ultimo)break;
  Z u=puente;
  for(auto &n:red){
    Z &v=n.cola[n.cursor];Z sig=n.r*u-n.k*v;
    v=n.z*(n.k*u+n.r*v);u=sig;
    if(++n.cursor==int(n.cola.size()))n.cursor=0;
  }
  flujo+=norm(u);
  Z A=h*u,B=h*u*fase; // mitades de ENERGÍA
  Z retorno=h*(A+B),otro=h*(A-B);
  lateral+=norm(otro);carga+=toma*norm(retorno);
  retorno*=sqrt(1-toma);
  fuente+=(ganancia-1)*norm(retorno);
  puente=sqrt(ganancia)*retorno;
  autocorr=max(autocorr,norm(puente));
 }
}
int main(){
 cout<<setprecision(12);
 prueba(16,"sincronizadas",0,0,1);
 prueba(32,"sincronizadas",0,0,1);
 prueba(16,"cuarto",acos(-1.)/2,0,1);
 prueba(16,"opuestas",acos(-1.),0,1);
 prueba(16,"extraccion",0,.1,1);
 prueba(16,"duplicador",0,0,2);
}
