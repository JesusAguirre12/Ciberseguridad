from PIL import Image
import numpy as np
import sstv

print("[*] Decodificando message.wav...")

res = sstv.decode_from_wav('message.wav')

# Si la función devuelve una lista/tupla (p. ej. [pixels, mode])
if isinstance(res, (list, tuple)):
    data = res[0]
else:
    data = res

# Convertir la matriz de píxeles en imagen PNG
if isinstance(data, np.ndarray):
    img = Image.fromarray(data)
else:
    img = Image.fromarray(np.array(data, dtype=np.uint8))

img.save('img.png')
print("[+] Imagen guardada con éxito como img.png")
