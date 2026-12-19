import zlib

s=input("ingrese el nombre del archivo a descomprimir: ")

data = open(f"{s}", "rb").read()
print(zlib.decompress(data))
