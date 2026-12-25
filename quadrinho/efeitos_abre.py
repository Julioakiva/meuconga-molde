# som da abertura: o corpo que desce, o rufo que acelera na batida do ponto, vento, clarão, bengala e passos
B=.5167 # uma batida do ponto
def lista(T1,T2,T3,T4,FIM,T0=.40,A2=1.02,A3=1.38,TP=1.54):
    Q=[[T0+.10,'pano',-13,{'d':.25}],[T0+.115,'peso',-7],[T0+.115,'tambor',-7,{'cr':.4}],[A2-.06,'soltaAr',-17,{'d':.4}],[A3+.02,'pano',-18,{'d':.3}]]
    t=T1-3*B;k=0
    while t<T1-.03: # o rufo aperta: colcheia, semicolcheia, fusa
        u=(t-T1+3*B)/(3*B);Q.append([round(t,3),'tambor',-16+9*u+(2 if k%2==0 else 0),{'cr':round(.25+.15*u,2)}]);k+=1;t+=B/2 if u<.32 else B/4 if u<.80 else B/8
    Q+=[[T1-2*B,'peso',-13],[T1-B,'peso',-11],[TP-.05,'rajada',-17,{'d':1.2}],[T1-B-.1,'sobe',-12,{'d':round(B+.1,2)}]]
    Q+=[[T1,'tambor',-1,{'cr':.6}],[T1-.02,'rajada',-10,{'d':1.1}],[T1+.02,'trovao',-10,{'d':1.1}],[T1+.10,'sobe',-12,{'d':round(T2-T1-.10,2)}]]
    p='x.x.xxx.';k=0;t=T1+B/4
    while t<T2-.05:
        if p[k%8]=='x':Q.append([round(t,3),'tambor',-10+4*(t-T1)/(T2-T1),{'cr':.2}])
        t+=B/4;k+=1
    Q+=[[T1+B,'tambor',-3,{'cr':.6}],[T2,'tambor',-2,{'cr':.8}],[T2+.02,'luz',-13,{'d':2.2}],[T3+.02,'pano',-13,{'d':.3}],[T3+.16,'brilho',-13],[T3+.45,'bengala',-8]]
    Q+=[[T4+a-.02,'passo',d] for a,d in((.23,-10),(.485,-7),(.80,-5))]+[[T4+.86,'soltaAr',-15,{'d':.3}],[FIM-.42,'puxaAr',-12,{'d':.40}]] # ela vem descalça, passo macio
    return Q
