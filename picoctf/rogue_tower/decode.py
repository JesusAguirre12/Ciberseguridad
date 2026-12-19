import base64

text = base64.b64decode("R1pUXnNjdkJFA1BEA2hTCltfaEUAQANLaFJWUwdSVgFTTg==")
key = b"73710709"
key = bytes([b ^ key[i%8] for i, b in enumerate(text)])
print("Clave encontrada:", key.decode())