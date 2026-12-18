import sys,base64
S=None
t=open("template.html").read()
b64=lambda p:"data:image/png;base64,"+base64.b64encode(open(p,'rb').read()).decode()
out=t.replace("__MSGS__",open("assets/mensajes.json").read()).replace("__LOGO__",b64("assets/logo-feminario.png")).replace("__SPARK__",b64("assets/destello.png")).replace("__WM__",b64("assets/marca-agua.png")).replace("__FONDO__","data:image/jpeg;base64,"+base64.b64encode(open("assets/fondo.jpg","rb").read()).decode()).replace("__E1__",b64("assets/forma-estrella-morada.png")).replace("__E2__",b64("assets/forma-estrella.png")).replace("__FUND__","data:image/jpeg;base64,"+base64.b64encode(open("assets/fundadoras.jpg","rb").read()).decode())
assert "__" not in out.replace("__proto__","")
pass
skel='<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>[hidden]{display:none!important}body{margin:0}img{max-width:100%}</style></head><body>\n'
open("index.html","w").write(skel+out+"\n</body></html>\n")
print("built",len(out))
