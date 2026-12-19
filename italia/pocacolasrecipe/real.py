d = open("smth", "rb").read()
s = d.find(b"PK\x03\x04")
e = d.find(b"--5470659b38b6efd5d9a050d1ca4a4772--", s)
open("archivo.zip", "wb").write(d[s:e])
