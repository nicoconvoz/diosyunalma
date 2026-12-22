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
void libre(int res){
 Red R(res);Z x=1;double pico=0,peor=0;int jmax=0;
 for(int j=1;j<=10*(R.L+1)+(R.L+1)/2;j++){
  x=R.paso(x);
  if(norm(x)>pico){pico=norm(x);jmax=j;}
  if(j%(R.L+1)==0)peor=max(peor,abs(R.energia()+norm(x)-1));
 }
 cout<<"Libre "<<res<<" pico "<<pico<<" paso "<<jmax<<" error de balance "<<peor<<endl;
}
void jugar(int res,double objetivo){
 Red R(res);vector<Z> h;double e=0;
 // Un impulso, seguido de silencio. Registro sólo en la costura.
 while(e<objetivo && h.size()<2*R.L){
  Z v=R.paso(h.empty()?1.:0.);h.push_back(v);e+=norm(v);
 }
 int N=h.size();
 if(e<objetivo || abs(e+R.energia()-1)>1e-9)abort();
 cout<<res<<" umbral "<<objetivo<<" muestras "<<N<<" capturado "<<e<<endl;
 for(int modo=0;modo<6;modo++){
  if(objetivo<.999999 && modo!=3)continue;
  Red B=R; // Cada control parte del mismo estado residual, sin vaciar la red
  vector<Z> y(2*N);double pico=0,total=0,reemitido=0;int jmax=0;
  for(int j=0;j<2*N;j++){
   Z v=0;
   if(j<N){
    v=h[((modo&1)||modo>=4)?N-1-j:j];
    if((modo&2)||modo>=4)v=conj(v);
    if(modo>=4){
     double paso=2*acos(-1.)/(modo==4?4:16);
     v=polar(abs(v),paso*round(arg(v)/paso));
    }
   }
   reemitido+=norm(v);y[j]=B.paso(v);total+=norm(y[j]);
   if(norm(y[j])>pico){pico=norm(y[j]);jmax=j;}
  }
  double err=abs(total+B.energia()-1);
  if(err>1e-9||abs(reemitido-e)>1e-9)abort();
  cout<<" modo "<<modo<<" foco "<<norm(y[N-1])<<" pico "<<pico<<" desfase "<<jmax-N+1<<" balance "<<err<<endl;
  if(res==32 && objetivo==.999999 && modo==3){
   ofstream g("ondas.csv");g<<"j,h_re,h_im,y_re,y_im\n"<<setprecision(17);
   for(int j=0;j<2*N;j++)g<<j<<","<<(j<N?h[j].real():0)<<","<<(j<N?h[j].imag():0)<<","<<y[j].real()<<","<<y[j].imag()<<"\n";
  }
 }
}
int main(){
 cout<<setprecision(13);
 libre(32);
 for(double t:{.5,.9,.99,.999999})jugar(32,t);
 jugar(16,.999999);
}
