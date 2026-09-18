from hashlib import sha256
from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import pad,unpad

msg="24823b2b2d104b36ad2078cafc8d98f22488e78df83b29f507d9b910ad51a464"
msg=bytes.fromhex(msg)

def decrypt(msg, key):
    new_key = sha256(str(key).encode()).digest()[:16]
    decry = AES.new(new_key, AES.MODE_ECB)
    padded=decry.decrypt(msg)
    try:
        real=unpad(padded,AES.block_size).decode('utf-8')
    except:
        return
    if("picoCTF" in real):
        print(real)

MIDDLE=1770242615
RANGE=300

for i in range(MIDDLE-RANGE,MIDDLE+RANGE+1):
    decrypt(msg,i)