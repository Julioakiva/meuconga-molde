# tempo do ponto do Tranca Rua inteiro (as duas voltas): batidas, bocas, passos e legendas. A letra e a música ficam fora do repositório, em audios/
import os,json
AQ=os.path.dirname(os.path.abspath(__file__));MO=os.environ.get('MOLDE','/home/user/meuconga-molde');PA=MO+'/audios/ponto-tranca-rua/'
FPS=30;T0=0;N=1254;D=N/FPS;v=lambda s:s # o vídeo começa junto com a gravação
J=json.load(open(PA+'letra.json'));LETRA=[l.strip() for l in open(PA+'letra.txt',encoding='utf8') if l.strip()]
BAT=list(J['batidas']);p=sum(b-a for a,b in zip(BAT[-9:],BAT[-8:]))/8;BAT=[BAT[0]-p]+BAT
while BAT[-1]<D+2:BAT.append(BAT[-1]+p)
GOLPES=sorted(BAT+[(a+b)/2 for a,b in zip(BAT,BAT[1:])]) # batida e contratempo
def batida(t): # (número da batida, há quanto tempo bateu, quanto falta para a próxima)
    k=max((i for i,b in enumerate(BAT) if b<=t+.017),default=0);return k,max(0,t-BAT[k]),BAT[k+1]-t
perto=lambda s:min(BAT,key=lambda b:abs(b-s)) # batida mais perto de um segundo
# sílabas cantadas: (começo, fim) na gravação; a boca abre na vogal
SIL=[(.92,1.14),(1.22,1.62),(1.68,1.92),(2.02,2.34),(2.42,3.93),(3.96,4.18),(4.22,4.54),(4.60,4.82),(4.95,5.24),(5.32,5.48),(5.62,7.22),(7.60,8.74),(8.80,8.90),(8.97,9.07),(9.14,9.26),(9.32,9.42),(9.46,9.58),(9.62,9.78),(9.84,9.98),(10.04,10.22),(10.46,10.70),(10.83,10.93),(10.98,11.17),(11.21,11.38),(11.62,11.76),(11.82,11.90),(11.93,12.12),(12.28,12.48),(12.58,12.76),(12.80,12.95),(13.07,13.52),
 (14.84,15.66),(15.75,16.18),(16.23,16.43),(16.49,16.88),(18.66,18.98),(19.12,19.32),(19.40,19.74),(19.85,20.06),(20.15,21.97),(22.12,23.20),(23.26,23.44),(23.53,23.62),(23.68,23.80),(23.86,23.94),(23.98,24.16),(24.21,24.36),(24.41,24.56),(24.62,24.80),(25.02,25.28),(25.41,25.50),(25.57,25.76),(25.82,26.00),(26.22,26.36),(26.42,26.49),(26.53,26.70),(26.85,27.10),(27.16,27.36),(27.39,27.54),(27.66,28.08),
 (28.72,28.79),(28.85,28.92),(28.98,29.46),(29.60,29.67),(29.73,29.84),(29.90,30.36),(30.50,30.58),(30.65,30.78),(30.85,32.05),(32.45,32.58),(32.66,32.80),(32.86,33.06),(33.15,33.34),(33.40,33.48),(33.55,33.64),(33.70,33.87),(33.95,34.38),(34.50,34.58),(34.65,34.75),(34.81,34.93),(35.00,35.86),
 (36.10,36.20),(36.25,36.33),(36.38,36.50),(36.56,36.64),(36.70,36.80),(36.86,37.02),(37.16,37.25),(37.30,37.38),(37.43,37.52),(37.57,37.63),(37.69,37.79),(37.85,37.92),(37.98,38.05),(38.10,38.20),(38.30,38.39),(38.45,38.55),(38.61,38.70),(38.76,38.88),(38.94,39.02),(39.07,39.15),(39.21,39.62)]
def canta(t,atraso=0): # boca aberta?
    s=t+.02-atraso;return int(any(a-.02<=s<b-.035 for a,b in SIL))
BO=[canta((i+.5)/FPS) for i in range(N)]
# cenas: começo de cada uma, na batida
CENAS=[('abre',0),('oga',2.12),('lua',3.93),('escurece',5.75),('agacha',7.58),('sombra',9.82),('fumaca',11.64),('chegou',12.54),
 ('vem',14.35),('entrega',16.64),('agradece',18.47),('passo',20.27),('gira',22.13),('ri',24.43),('contraluz',26.22),('apareceu',27.14),
 ('laroye1',28.57),('laroye2',29.46),('laroye3',30.36),('mojuba1',32.25),('mojuba2',33.36),('mojuba3',34.47),('odara',35.93),('fe',37.11),('todos',38.26),('final',39.57)]
CORT=[round(round(a*FPS)/FPS,5) for _,a in CENAS]+[D];INI={n:c for (n,_),c in zip(CENAS,CORT)}
def _l(k,a,b=None):P=LETRA[k].split();return ' '.join(P[a:b]) # pedaço de um verso
def _volta(k,T): # as legendas de uma volta (cinco versos a partir do verso k); T = onde cada pedaço começa e acaba
    P=[_l(k,0),_l(k+1,0,2),_l(k+1,2)+'…',_l(k+2,0,1)+'…',_l(k+2,1),_l(k+3,0,3),_l(k+3,3),_l(k+4,0,2),_l(k+4,2)+'!'];Z=(118,122,122,140,116,116,132,136,158);return [(a,b,x,z,'CRE' if j<6 else 'OUR') for j,((a,b),x,z) in enumerate(zip(T,P,Z))]
LEG=_volta(0,[(2.12,3.93),(3.95,4.58),(4.58,7.34),(7.58,8.78),(8.78,9.80),(9.80,10.42),(10.42,11.60),(11.64,12.22),(12.22,14.10)])+_volta(5,[(14.80,16.98),(18.60,19.36),(19.36,22.05),(22.10,23.24),(23.24,24.38),(24.38,24.98),(24.98,26.16),(26.22,26.82),(26.82,28.45)])
LEG+=[(36.06,37.11,_l(12,0),124,'OUR'),(37.12,37.53,_l(13,0,3),118,'OUR'),(37.53,38.26,_l(13,3),122,'OUR'),(38.26,38.90,_l(14,0,3),118,'OUR'),(38.90,39.95,_l(14,3),126,'OUR')]
GRITO=[(28.70,29.44,'LAROYÊ!',28.98),(29.46,30.36,'LAROYÊ!',29.90),(30.38,32.13,'LAROYÊ!',30.85),(32.33,33.36,'É MOJUBÁ!',33.15),(33.38,34.47,'É MOJUBÁ!',33.95),(34.49,35.85,'É MOJUBÁ!',35.00)] # começo, fim, letreiro, hora da sílaba forte
if __name__=='__main__':print('duração',round(D,2),'quadros',N,'batidas',len(BAT),'maior cena',round(max(b-a for a,b in zip(CORT,CORT[1:])),2));print([(round(a,2),round(z,2),len(x)) for a,z,x,_,_ in LEG]);print([(n,round(c,2),round(perto(c)-c,2)) for (n,_),c in zip(CENAS,CORT)])
