import base64

text = base64.b64decode("R1pUXnNjdkJFA1BEA2hTCltfaEUAQANLaFJWUwdSVgFTTg==")
pico = b"picoCTF{"
key = bytes([c ^ p for c, p in zip(text[:8], pico)])
print("Clave encontrada:", key.decode())