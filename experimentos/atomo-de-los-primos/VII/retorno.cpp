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
struct Nodo{double r,k;Z z;int pos;vector<Z> x;};
struct Red{
 vector<Nodo> n;int L=0;
 Red(int res){
  ifstream f("piezas.csv");string s;getline(f,s);
  while(getline(f,s)){replace(s.begin(),s.end(),',',' ');istringstream fila(s);
   double p,a,l,ang,r,k;if(!(fila>>p>>a>>l>>ang>>r>>k))abort();
   int d=lround(res*l);L+=d;n.push_back({r,k,polar(1.,ang),0,vector<Z>(d)});
  }if(n.size()!=427)abort();
 }
 Z paso(Z u){
  for(auto &b:n){Z &v=b.x[b.pos];Z w=b.r*u-b.k*v;v=b.z*(b.k*u+b.r*v);u=w;if(++b.pos==int(b.x.size()))b.pos=0;}
  return u;
 }
 double energia()const{double e=0;for(auto &b:n)for(auto v:b.x)e+=norm(v);return e;}
};
#include <random>
Z inversa(Red& R,Z w,double error) {
 for(auto it=R.n.rbegin();it!=R.n.rend();++it){
  Nodo& b=*it;
  if(--b.pos<0)b.pos=int(b.x.size())-1;
  Z& v=b.x[b.pos];Z y=conj(b.z)*v;
  if(error!=0)y*=Z(cos(error),sin(error));
  Z u=b.r*w+b.k*y;v=-b.k*w+b.r*y;w=u;
 }
 return w;
}
void ensayo(int res, string tipo, double error=0){
 Red R(res);
 Z x=1.;
 bool disperso=(tipo=="aleatorio");
 if(disperso){
  mt19937 gen(427);normal_distribution<double> d;
  for(auto& b:R.n)for(auto& v:b.x)v=Z(d(gen),d(gen));
  double s=sqrt(R.energia()+norm(x));x/=s;for(auto& b:R.n)for(auto& v:b.x)v/=s;
 }
 const Red original=R;const Z x0=x;
 int N=R.L+1;
 // Reloj cíclico interno. No almacena las amplitudes previas.
 int fase=0;double pico=0,mitad=0,peor=0;
 for(int j=0;j<2*N;j++){
  if(fase<N||tipo=="libre"||tipo=="solo_puerto") x=R.paso(x);
  else x=inversa(R,x,error);
  fase=(fase+1)%(2*N);
  if(fase==N){mitad=R.energia();if(tipo=="solo_puerto")x=conj(x);}
  if(j<2*N-1)pico=max(pico,norm(x));
  if(fase%4096==0||fase==N)peor=max(peor,abs(R.energia()+norm(x)-1));
 }
 double err=norm(x-x0);Z corr=conj(x0)*x;
 for(int i=0;i<427;i++){
  auto &b=R.n[i];auto& init=original.n[i];
  for(size_t j=0;j<b.x.size();j++){
   Z y=b.x[(j+b.pos)%b.x.size()];
   err+=norm(y-init.x[j]);corr+=conj(init.x[j])*y;
  }
 }
 cout<<tipo<<" res="<<res<<" T="<<N<<" error_rad="<<error<<" E_interna_T="<<mitad<<" pico_antes="<<pico<<" E_puerto_final="<<norm(x)<<" fidelidad="<<norm(corr)<<" distancia="<<sqrt(err)<<" error_balance="<<peor<<endl;
 if(error==0&&(tipo=="reloj"||disperso)&&err>1e-18)abort();
}
int main(){
 cout<<setprecision(14);
 for(string s:{"libre","solo_puerto","reloj","aleatorio"})ensayo(32,s);
 ensayo(16,"reloj");
 for(double e:{.001,.01,.1})ensayo(32,"desajuste",e);
}
