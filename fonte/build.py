import base64,json
I={n:'data:image/webp;base64,'+base64.b64encode(open('imagens/'+n+'.webp','rb').read()).decode() for n in 'hero cena shampoo mascara condicionador leavein oleo creme serum gloss'.split()}
s=open('s.html').read().replace('__IMG__',json.dumps(I))
open('../index.html','w').write(s)
