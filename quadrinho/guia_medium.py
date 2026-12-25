# a guia do médium também fica preta e vermelha neste vídeo (a mesma pessoa, a mesma guia)
from guia import troca,pinta
Q='../quadrinho/'
B={'medium-original':[(318,318),(345,318),(350,400),(378,462),(406,400),(410,318),(438,318),(432,420),(404,494),(376,500),(350,494),(322,420)],
 'medium-gira-original':[(318,322),(345,322),(350,405),(378,466),(406,405),(410,322),(438,322),(434,424),(404,500),(376,506),(350,500),(320,424)],
 'medium-agacha1':[(300,560),(330,560),(338,670),(378,742),(416,670),(424,560),(452,560),(446,690),(408,780),(376,790),(344,780),(306,690)],
 'medium-agacha2':[(296,560),(326,560),(336,670),(376,742),(416,670),(424,560),(454,560),(448,690),(408,784),(376,792),(342,784),(302,690)],
 'medium-agacha3':[(292,604),(324,604),(334,710),(376,778),(418,710),(426,604),(456,604),(450,730),(408,822),(376,830),(340,822),(298,730)]}
for n,p in B.items():troca(Q+n+'.png',n+'.png',[(x+(12 if x>378 else -12)*(abs(x-378)>38),y+(8 if y>(min(q[1] for q in p)+130) else 0)) for x,y in p],1.3,5.2,True)
pinta('medium-original.png',[(321.7,378.6,4.2),(329.9,422.9,4.2),(333.1,430.8,4.2),(437.1,342.9,4.2)]);pinta('medium-gira-original.png',[(437.9,346.9,4.2)])
from PIL import Image
S=Image.new('RGB',(5*330,660),(118,150,92))
for k,(n,p) in enumerate(B.items()):
    x0,y0=min(q[0] for q in p)-6,min(q[1] for q in p)-6;x1,y1=max(q[0] for q in p)+6,max(q[1] for q in p)+6
    for j,o in enumerate((Q,'')):c=Image.open(o+n+'.png').convert('RGBA').crop((x0,y0,x1,y1));c=c.resize((325,int(325*c.height/c.width)),Image.LANCZOS).crop((0,60,325,385));S.paste(c,(k*330,j*330),c)
S.save('z-guia-medium.jpg',quality=90)
