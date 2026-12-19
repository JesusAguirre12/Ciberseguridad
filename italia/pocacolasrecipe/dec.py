name=input("ingresa el nombre del archivo a leer: ")
idx=input("ingresa el sufijo a agregar: ")
f=open(f"{name}","rb").read()
s=f.find(b"\xff\xd8\xff")
e=f.find(b"\xff\xd9",s)+2
open(f"image{idx}.jpeg","wb").write(f[s:e])
