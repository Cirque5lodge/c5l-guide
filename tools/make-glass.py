#!/usr/bin/env python3
# Draws the leadlight pictures for games.html. Every piece is a flat pane with a dark lead line, like the lodge's front door.
# Run it to print a page of all ten; paste one <svg> into the page that needs it.
import math
P=dict(amber='#e9ab3f',honey='#f3cf7a',cream='#f4ead0',ruby='#b3322f',coral='#e0714a',leaf='#3d7d4c',moss='#7ba65a',pine='#1f5546',sky='#9ccfdc',ice='#dcefee',teal='#4fa7a0',blue='#3b7396',night='#234a63',plum='#7a3650',wood='#a8643a',tan='#cf9558')
def pt(L): return ' '.join(f'{round(x,1):g},{round(y,1):g}' for x,y in L)
def poly(c,*L): return f'<polygon fill="{P[c]}" points="{pt(L)}"/>'
def circ(c,x,y,r): return f'<circle fill="{P[c]}" cx="{x:g}" cy="{y:g}" r="{r:g}"/>'
def path(c,d): return f'<path fill="{P[c]}" d="{d}"/>'
def line(d): return f'<path fill="none" d="{d}"/>'
def rays(cx,cy,n,cols,start=0):
    o=[]
    for i in range(n):
        a=start+2*math.pi*i/n;b=start+2*math.pi*(i+1)/n
        o.append(poly(cols[i%len(cols)],(cx,cy),(cx+340*math.cos(a),cy+340*math.sin(a)),(cx+340*math.cos(b),cy+340*math.sin(b))))
    return ''.join(o)
def rot(L,a,cx,cy):
    a=math.radians(a);return [(cx+(x-cx)*math.cos(a)-(y-cy)*math.sin(a),cy+(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in L]
def rect(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
G={}
# Gold Country: a cut nugget between hills
G['gold']=rays(100,118,14,['honey','cream'],.1)+poly('leaf',(0,176),(60,150),(110,182),(110,230),(0,230))+poly('moss',(90,190),(150,152),(200,178),(200,230),(90,230))+\
 poly('amber',(62,92),(92,70),(100,112))+poly('coral',(92,70),(130,78),(100,112))+poly('honey',(130,78),(146,112),(100,112))+poly('amber',(146,112),(128,146),(100,112))+poly('coral',(128,146),(84,150),(100,112))+poly('wood',(84,150),(56,124),(100,112))+poly('honey',(56,124),(62,92),(100,112))
# BANG!: sheriff's star
s=[]
for i in range(10):
    r=62 if i%2==0 else 27;a=-math.pi/2+i*math.pi/5;s.append((100+r*math.cos(a),116+r*math.sin(a)))
G['bang']=rays(100,116,20,['ruby','coral'])+''.join(poly('amber' if i%2 else 'honey',(100,116),s[i],s[(i+1)%10]) for i in range(10))+''.join(circ('cream',*s[i],6) for i in range(0,10,2))+circ('ruby',100,116,12)
# Mountain Goats: goat's head over peaks
G['goats']=rays(100,150,16,['sky','ice'],.1)+poly('blue',(-5,190),(38,112),(84,190))+poly('ice',(38,112),(52,136),(38,144),(25,135))+poly('blue',(116,190),(164,104),(210,190))+poly('ice',(164,104),(179,131),(163,142),(149,131))+poly('pine',(0,186),(200,186),(200,230),(0,230))+\
 path('wood','M88 98C82 62 58 48 40 62C58 62 68 76 74 106Z')+path('tan','M112 98C118 62 142 48 160 62C142 62 132 76 126 106Z')+poly('tan',(76,108),(44,112),(52,126),(78,124))+poly('tan',(124,108),(156,112),(148,126),(122,124))+\
 poly('cream',(100,92),(74,104),(80,144),(100,150))+poly('honey',(100,92),(126,104),(120,144),(100,150))+poly('ice',(80,144),(100,150),(100,178),(88,170))+poly('cream',(120,144),(100,150),(100,178),(112,170))+poly('tan',(90,176),(110,176),(100,204))+'<g fill="#1a1512" stroke="none"><circle cx="87" cy="122" r="4"/><circle cx="113" cy="122" r="4"/></g>'
# Railroad Ink: track to the hills
def tx(y,sgn): t=(y-112)/118; return 100+sgn*(5+58*t)
G['rail']=rays(100,112,18,['honey','coral','cream'])+poly('leaf',(-5,130),(48,88),(100,112),(60,230),(-5,230))+poly('moss',(205,130),(146,84),(100,112),(140,230),(205,230))+poly('tan',(95,112),(105,112),(163,230),(37,230))
for y,h in((120,5),(133,7),(149,9),(169,11),(193,13)): G['rail']+=poly('wood',(tx(y,-1)-5,y),(tx(y,1)+5,y),(tx(y+h,1)+6,y+h),(tx(y+h,-1)-6,y+h))
G['rail']+=poly('ice',(96,112),(98.5,112),(62,230),(50,230))+poly('ice',(101.5,112),(104,112),(150,230),(138,230))
# Forest Shuffle: three firs
def fir(x,y,s,c1,c2):
    o=poly('wood',(x-5*s,y+92*s),(x+5*s,y+92*s),(x+5*s,y+118*s),(x-5*s,y+118*s))
    for a,b,w in((52,96,38),(26,66,30),(0,38,21)): o+=poly(c1,(x,y+a*s),(x-w*s,y+b*s),(x,y+b*s))+poly(c2,(x,y+a*s),(x+w*s,y+b*s),(x,y+b*s))
    return o
G['forest']=rays(100,86,16,['sky','ice'],.2)+circ('honey',100,62,24)+poly('moss',(0,184),(100,170),(200,184),(200,230),(0,230))+fir(48,92,.88,'pine','leaf')+fir(154,84,.94,'leaf','moss')+fir(100,72,1.12,'pine','leaf')
# Unsurmountable: a path up one peak
G['peak']=rays(100,58,16,['cream','sky','ice'])+poly('night',(100,50),(8,206),(100,206))+poly('blue',(100,50),(192,206),(100,206))+poly('ice',(100,50),(76,91),(88,86),(100,98))+poly('cream',(100,50),(124,91),(112,86),(100,98))+poly('pine',(0,200),(200,200),(200,230),(0,230))+\
 poly('amber',(84,230),(108,230),(140,190),(120,190))+poly('honey',(120,190),(140,190),(84,158),(74,164))+poly('amber',(74,164),(84,158),(122,132),(112,130))+poly('honey',(112,130),(122,132),(97,106),(93,109))+line('M100 50V24')+poly('ruby',(100,24),(126,32),(100,41))
# Balderdash: an open book of words
G['words']=rays(100,132,18,['plum','coral','amber'],.1)+poly('cream',(100,110),(66,94),(22,102),(22,172),(66,164),(100,180))+poly('honey',(100,110),(134,94),(178,102),(178,172),(134,164),(100,180))+poly('ruby',(18,172),(66,164),(100,180),(134,164),(182,172),(182,184),(134,176),(100,193),(66,176),(18,184))+line('M34 118L64 112L88 122M34 134L64 128L88 138M34 150L64 144L88 154M112 122L136 112L166 118M112 138L136 128L166 134M112 154L136 144L166 150')+\
 path('ice','M70 34h60q12 0 12 12v16q0 12-12 12h-22l-10 16-3-16h-25q-12 0-12-12v-16q0-12 12-12Z')+circ('ruby',82,54,5)+circ('amber',100,54,5)+circ('teal',118,54,5)
# Uno Splash: fanned cards over water
G['splash']=rays(100,170,18,['ice','sky'])
for a,c,d in((-26,'ruby','cream'),(0,'amber','cream'),(26,'leaf','cream')):
    G['splash']+=poly(c,*rot(rect(74,48,52,84),a,100,176))
    x,y=rot([(100,90)],a,100,176)[0]; G['splash']+=circ(d,x,y,16)
G['splash']+=path('teal','M0 150q16-18 34 0t34 0t34 0t34 0t34 0t34 0V230H0Z')+path('blue','M-14 174q16-16 34 0t34 0t34 0t34 0t34 0t34 0t34 0V230H-14Z')+path('night','M0 200q16-14 34 0t34 0t34 0t34 0t34 0t34 0V230H0Z')
for x,y,r in((30,120,8),(168,116,9),(148,138,5)): G['splash']+=path('teal',f'M{x} {y-r*1.7}q{r} {r*1.1} {r} {r*1.7}a{r} {r} 0 0 1-{2*r} 0q0-{r*.6} {r}-{r*1.7}Z')
# Jenga: a tower with one block out
G['tower']=rays(100,120,16,['teal','sky','ice'])+poly('plum',(0,196),(200,196),(200,230),(0,230))
C=['tan','honey','amber','wood','cream']
for i in range(9):
    y=180-i*16
    if i%2==0:
        for j in range(3): 
            if i==4 and j==2: continue
            G['tower']+=poly(C[(i+j)%5],*rect(67+j*22,y,22,16))
    else: G['tower']+=poly(C[(i+1)%5],*(rect(67,y,66,16) if i!=5 else rect(92,y,66,16)))
# Badminton: shuttlecock
G['shuttle']=rays(100,180,18,['moss','leaf','sky'])
F=[(38,58),(62,42),(88,36),(112,36),(138,42),(162,58)]
for i in range(5): G['shuttle']+=poly('cream' if i%2==0 else 'ice',F[i],F[i+1],(88+(i+1)*4.8,150),(88+i*4.8,150))
G['shuttle']+=line('M54 86Q100 66 146 86M68 116Q100 102 132 116')+path('ruby','M84 148h32v14q0 18-16 18t-16-18Z')+line('M84 160h32')
def svg(k,cls='glass'):
    b=''.join(poly(['amber','ruby','honey','leaf'][i%4],*q) for i,q in enumerate(
        [[(0,y),(12,y),(12,y+25),(0,y+25)] for y in range(100,225,25)]+[[(188,y),(200,y),(200,y+25),(188,y+25)] for y in range(100,225,25)]))
    n=11
    for i in range(n):
        a,c=math.pi+math.pi*i/n,math.pi+math.pi*(i+1)/n
        b+=poly(['amber','coral','honey','ruby','amber','leaf','amber','ruby','honey','coral','amber'][i],*[(100+r*math.cos(t),100+r*math.sin(t)) for r,t in((104,a),(104,c),(88,c),(88,a))])
    return f'<svg class="{cls}" viewBox="0 0 200 225" aria-hidden="true"><g stroke="#1a1512" stroke-width="3" stroke-linejoin="round">{G[k]}{b}</g></svg>'
if __name__=='__main__': open('/dev/stdout','w').write('<body style="background:#112836;display:grid;grid-template-columns:repeat(5,200px);gap:20px"><style>svg{border-radius:100px 100px 4px 4px;border:5px solid #1a1512}</style>'+''.join(svg(k) for k in G))
