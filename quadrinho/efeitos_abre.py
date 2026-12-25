# som da abertura: atabaque, o corpo que desce, o rufo que acelera, vento, clarão, bengala e passos
def lista(T1,T2,T3,T4,FIM,T0=.46,A2=1.10,A3=1.38,TP=1.52):
    Q=[[.02,'tambor',-8,{'cr':.35}],[.30,'tambor',-13,{'cr':.35}],[T0+.10,'pano',-13,{'d':.25}],[T0+.13,'peso',-9],[T0+.14,'tambor',-7,{'cr':.4}],[A2-.06,'soltaAr',-15,{'d':.4}],[A3+.02,'pano',-18,{'d':.3}]]
    t=T0+.52;k=0
    while t<T1-.05: # o rufo vai apertando até a incorporação
        u=(t-T0-.52)/(T1-T0-.52);Q.append([round(t,3),'tambor',-15+8.5*u+(1.5 if k%2==0 else 0),{'cr':round(.25+.15*u,2)}]);t+=.25-.172*u**.8;k+=1
    Q+=[[TP-.05,'rajada',-15,{'d':.7}],[TP,'sobe',-11,{'d':round(T1-TP,2)}],[T1-.32,'puxaAr',-13,{'d':.28}]]
    Q+=[[T1,'tambor',-1,{'cr':.6}],[T1-.02,'rajada',-9,{'d':.9}],[T1+.02,'trovao',-9,{'d':1.0}],[T1+.10,'sobe',-11,{'d':round(T2-T1-.10,2)}]]
    p='x.xxx.xx';k=0;t=T1+.13
    while t<T2-.05:
        if p[k%8]=='x':Q.append([round(t,3),'tambor',-9+4*(t-T1)/(T2-T1),{'cr':.2}])
        t+=.095;k+=1
    Q+=[[T2,'tambor',-2,{'cr':.8}],[T2+.02,'luz',-13,{'d':2.2}],[T3+.02,'pano',-13,{'d':.3}],[T3+.16,'brilho',-13],[T3+.45,'bengala',-8]]
    Q+=[[T4+a-.02,'passo',d] for a,d in((.23,-14),(.485,-11),(.80,-9))]+[[T4+.86,'soltaAr',-15,{'d':.3}],[FIM-.42,'puxaAr',-12,{'d':.40}]] # ela vem descalça, passo macio
    return Q
