import base64,json
I={n:'data:image/webp;base64,'+base64.b64encode(open('imagens/'+n+'.webp','rb').read()).decode() for n in 'girl profile shampoo mascara condicionador leavein oleo creme serum gloss'.split()}
drip="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 340 30' preserveAspectRatio='none'%3E%3Cpath d='M0 0H340V3C320 3 318 8 316 17S300 24 298 14 290 4 260 4 238 10 236 24 218 32 216 18 205 4 170 4 150 8 148 14 134 18 132 10 120 3 90 3 76 10 74 22 56 30 54 16 42 3 0 3Z'/%3E%3C/svg%3E"
s=open('s.html').read().replace('DRIP',drip).replace('__IMG__',json.dumps(I))
open('../index.html','w').write(s)
