# tempo do ponto do Tranca Rua: batidas, bocas e legendas (a letra e a música ficam fora do repositório, em audios/)
import os,json
AQ=os.path.dirname(os.path.abspath(__file__));MO=os.environ.get('MOLDE','/home/user/meuconga-molde');PA=MO+'/audios/ponto-tranca-rua/'
FPS=30;T0=14.33;FIM_=41.82;v=lambda s:round(s-T0,3) # segundo da gravação -> segundo do vídeo
J=json.load(open(PA+'letra.json'));LETRA=[l.strip() for l in open(PA+'letra.txt',encoding='utf8') if l.strip()][5:] # os dez versos da segunda volta
D=FIM_-T0;N=int(D*FPS);D=N/FPS
BAT=[b-T0 for b in J['batidas'] if b>T0-1.2];p=sum(b-a for a,b in zip(BAT[-9:],BAT[-8:]))/8
while BAT[-1]<D+2:BAT.append(BAT[-1]+p)
GOLPES=sorted(BAT+[(a+b)/2 for a,b in zip(BAT,BAT[1:])]) # batida e contratempo
def batida(t): # (número da batida, há quanto tempo bateu, quanto falta para a próxima)
    k=max((i for i,b in enumerate(BAT) if b<=t+.017),default=0);return k,max(0,t-BAT[k]),BAT[k+1]-t
# sílabas cantadas: (começo, fim) na gravação; a boca abre na vogal
SIL=[(14.80,15.52),(15.70,15.98),(16.05,16.30),(16.45,16.64),(16.70,16.86),(18.55,18.60),(18.67,18.95),(19.02,19.30),(19.40,19.53),(19.64,19.98),(20.10,21.95),(22.12,23.28),(23.38,23.46),(23.54,23.66),(23.72,23.84),(23.90,24.00),(24.06,24.16),(24.22,24.32),(24.38,24.46),(24.52,24.76),(24.90,25.00),(25.06,25.15),(25.21,25.32),(25.38,25.56),(26.02,26.14),(26.20,26.34),(26.42,26.54),(26.60,26.70),(26.78,26.86),(26.92,27.00),(27.04,27.11),(27.17,27.92),
 (28.72,28.79),(28.85,28.92),(28.98,29.46),(29.60,29.67),(29.73,29.84),(29.90,30.36),(30.50,30.58),(30.65,30.78),(30.85,32.05),(32.45,32.58),(32.66,32.80),(32.86,33.06),(33.15,33.34),(33.40,33.48),(33.55,33.64),(33.70,33.87),(33.95,34.38),(34.50,34.58),(34.65,34.75),(34.81,34.93),(35.00,35.86),
 (36.10,36.20),(36.25,36.33),(36.38,36.50),(36.56,36.64),(36.70,36.80),(36.86,37.02),(37.16,37.25),(37.30,37.38),(37.43,37.52),(37.57,37.63),(37.69,37.79),(37.85,37.92),(37.98,38.05),(38.10,38.20),(38.30,38.39),(38.45,38.55),(38.61,38.70),(38.76,38.88),(38.94,39.02),(39.07,39.15),(39.21,39.62)]
def canta(t,atraso=0): # boca aberta?
    s=t+T0+.02-atraso;return int(any(a-.02<=s<b-.035 for a,b in SIL))
BO=[canta((i+.5)/FPS) for i in range(N)]
# cenas: começo no vídeo
CENAS=[('rosto',0),('oga',1.86),('lua',4.14),('escurece',5.94),('agacha',7.80),('sombra',9.86),('fumaca',11.45),('chegou',12.80),('laroye1',14.24),('laroye2',15.13),('laroye3',16.03),('mojuba1',17.92),('mojuba2',19.03),('mojuba3',20.14),('odara',21.63),('fe',22.78),('todos',23.93),('final',25.24)]
CORT=[round(round(a*FPS)/FPS,5) for _,a in CENAS]+[D]
def _l(k,a,b=None):P=LETRA[k].split();return ' '.join(P[a:b]) # pedaço de um verso
LEG=[(1.86,3.36,_l(0,0),118),(v(18.52),v(19.34),_l(1,0,2),122),(v(19.34),v(21.98),_l(1,2)+'…',122),(v(22.08),v(23.33),_l(2,0,1)+'…',140),(v(23.33),v(24.17),_l(2,1),116),(v(24.17),v(24.86),_l(3,0,3),116),(v(24.86),11.45,_l(3,3),132),(v(25.96),v(26.74),_l(4,0,2),136),(v(26.74),14.10,_l(4,2)+'!',158),(v(36.06),v(37.12),_l(7,0),124),(v(37.12),v(37.53),_l(8,0,3),118),(v(37.53),v(38.26),_l(8,3),122),(v(38.26),v(38.90),_l(9,0,3),118),(v(38.90),v(39.95),_l(9,3),126)]
GRITO=[(v(28.70),15.13,'LAROYÊ!',v(28.98)),(15.13,16.03,'LAROYÊ!',v(29.90)),(16.05,17.80,'LAROYÊ!',v(30.85)),(18.00,19.03,'É MOJUBÁ!',v(33.15)),(19.05,20.14,'É MOJUBÁ!',v(33.95)),(20.16,21.52,'É MOJUBÁ!',v(35.00))] # começo, fim, letreiro, hora da sílaba forte
if __name__=='__main__':print('duração',round(D,2),'quadros',N,'batidas',len(BAT),[round(b,2) for b in BAT[:6]],'maior cena',round(max(b-a for a,b in zip(CORT,CORT[1:])),2));print([(round(a,2),round(z,2)) for a,z,_,_ in LEG])
