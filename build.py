t=open('plantilla.html').read(); m=open('mapa.json').read()
open('../index.html','w').write(t.replace('/*MAPA*/null',m.replace('</','<\\/')))
