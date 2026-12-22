#!/usr/bin/env python3
# Draws the small square leadlight pictures for places with no free photo (food.html, things-to-do.html).
# tile('beer') returns one <svg>; the names are the keys of T. Run it to print them all.
import importlib.util, pathlib
_s=importlib.util.spec_from_file_location('glass',pathlib.Path(__file__).with_name('make-glass.py'));_g=importlib.util.module_from_spec(_s);_s.loader.exec_module(_g)
poly,circ,path,line,rot,rect,P=_g.poly,_g.circ,_g.path,_g.line,_g.rot,_g.rect,_g.P
import math
def bg(cx,cy,cols,n=12):
    o=''
    for i in range(n):
        a,b=2*math.pi*i/n+.13,2*math.pi*(i+1)/n+.13
        o+=poly(cols[i%len(cols)],(cx,cy),(cx+190*math.cos(a),cy+190*math.sin(a)),(cx+190*math.cos(b),cy+190*math.sin(b)))
    return o
T={}
T['beer']=bg(60,60,['blue','teal'])+path('ice','M80 52h12q10 0 10 10v14q0 10-10 10H80v-8h10q4 0 4-4V64q0-4-4-4H80Z')+poly('amber',(32,46),(82,46),(80,102),(34,102))+line('M48 46v56M66 46v56')+path('cream','M26 46q-4-14 10-15 4-13 18-9 12-8 20 3 15 0 13 21Z')
T['grapes']=bg(60,60,['honey','cream'])+path('leaf','M60 34C44 12 22 16 16 30c14 14 30 14 44 4Z')+path('moss','M60 34c8-20 32-22 42-10-8 16-26 18-42 10Z')+''.join(circ('plum' if (r+c)%2 else 'ruby',60+(c-(4-r-1)/2)*20,46+r*17,10.5) for r in range(4) for c in range(4-r))
T['gin']=bg(60,60,['sky','ice'])+path('leaf','M48 16h16v20q14 6 14 22v44H34V58q0-16 14-22Z')+poly('wood',(47,10),(65,10),(65,20),(47,20))+poly('cream',(34,62),(78,62),(78,88),(34,88))+circ('ruby',56,75,7)+path('honey','M84 78h24l-3 24H87Z')
T['horseshoe']=bg(60,60,['moss','leaf'])+path('amber','M28 18h18c-10 24-10 52 14 52S84 42 74 18h18c18 44 2 84-32 84S10 62 28 18Z')+''.join(circ('night',x,y,3.5) for x,y in((29,40),(27,60),(38,80),(82,80),(93,60),(91,40)))
T['swing']=bg(60,20,['sky','ice'])+poly('moss',(0,98),(120,98),(120,120),(0,120))+poly('ruby',(18,18),(102,18),(102,27),(18,27))+poly('wood',(20,27),(30,27),(18,102),(8,102))+poly('wood',(90,27),(100,27),(112,102),(102,102))+line('M48 27L42 78M72 27L66 78')+poly('amber',(34,76),(74,76),(74,85),(34,85))
T['palette']=bg(60,60,['coral','honey'])+path('cream','M60 20c30 0 46 18 46 38 0 14-12 18-22 16-10-1-13 5-9 12 4 9-4 16-17 16-26 0-44-18-44-42s20-40 46-40Z')+circ('ruby',40,46,8)+circ('teal',62,37,8)+circ('amber',83,48,8)+circ('leaf',35,68,8)
T['pizza']=bg(60,60,['teal','ice'])+path('wood','M14 34Q60 6 106 34L100 46Q60 22 20 46Z')+poly('honey',(20,46),(38,36),(60,32),(82,36),(100,46),(60,110))+circ('ruby',48,52,8)+circ('ruby',73,55,8)+circ('ruby',60,78,8)+circ('leaf',60,43,4)
T['cocktail']=bg(60,48,['plum','coral'])+poly('ice',(18,28),(102,28),(60,70))+poly('amber',(30,40),(90,40),(60,70))+poly('ice',(57,70),(63,70),(63,100),(57,100))+poly('ice',(38,100),(82,100),(82,107),(38,107))+circ('leaf',82,30,9)+line('M82 30L66 52')
T['pasta']=bg(60,50,['cream','leaf','cream','ruby'])+path('honey','M24 60q0-28 36-28t36 28Z')+line('M34 60q0-18 26-18t26 18M46 60q0-9 14-9t14 9')+circ('ruby',60,34,8)+path('blue','M12 60h96q-4 40-36 44H48Q16 100 12 60Z')
T['coffee']=bg(60,46,['tan','honey'])+path('cream','M84 56h8q14 0 14 13t-14 13h-8v-8h7q6 0 6-5t-6-5h-7Z')+path('ruby','M24 50h62v26q0 22-22 22H46Q24 98 24 76Z')+poly('wood',(24,50),(86,50),(86,59),(24,59))+poly('cream',(14,98),(98,98),(92,107),(20,107))+line('M42 40q-7-8 0-15t0-13M60 40q-7-8 0-15t0-13')
T['bread']=bg(60,60,['sky','cream'])+path('amber','M14 78Q8 48 40 40 78 28 100 44 118 62 102 82 60 96 14 78Z')+path('honey','M34 46l10 26 9 2-9-32ZM56 38l9 33 9 0-8-35ZM79 36l7 32 8-3-6-28Z')
T['fuel']=bg(60,60,['honey','ice'])+poly('ruby',(26,18),(76,18),(76,100),(26,100))+poly('cream',(34,28),(68,28),(68,52),(34,52))+poly('night',(18,100),(84,100),(84,109),(18,109))+path('night','M76 58h8q8 0 8 8v18q0 5 4 5t4-5V52L88 38l5-5 15 16v36q0 13-12 13T84 85V67h-8Z')+line('M42 40h18')
T['plate']=bg(60,60,['moss','cream'])+circ('ice',60,60,32)+circ('cream',60,60,20)+path('amber','M12 22h5v18h3V22h5v22q0 6-4 8v50h-7V52q-4-2-4-8V22Z')+path('amber','M98 20q10 6 10 30v12h-5v40h-7Z')
def tile(k): return f'<svg class="thumb" viewBox="0 0 120 120" aria-hidden="true"><g stroke="#1a1512" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">{T[k]}</g></svg>'
if __name__=='__main__': print('<body style="background:#eef3f4"><style>svg{width:160px;margin:8px;border-radius:8px}</style>'+''.join(map(tile,T)))
