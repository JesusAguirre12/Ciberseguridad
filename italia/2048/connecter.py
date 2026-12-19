from pwn import remote
r = remote("2048.challs.olicyber.it",10007)
r.log_level='error'

def send(s):
    r.send(s.encode())
def sendl(s):
    r.sendline(s.encode())
def recvl():
    return r.recvline().decode()
def recv():
    return r.recv().decode()
    
recvl()
recvl()
types=["SOMMA","PRODOTTO","DIFFERENZA","POTENZA","DIVISIONE_INTERA"]
for i in range(2049):
    s=recv()
    if(i>=2047):
        print(s)
    if((i+1)%100==0):
        print(i+1)
    
    j=0
    for el in types:
        if el in s:
            nums=s[len(el)+1:len(s)-1:1]
            a=int(nums[0:(nums.find(" ")+1):1])
            b=int(nums[(nums.find(" ")):len(nums):1])
            res=0
            if(j==0):
                res=a+b
            elif j==1:
                res=a*b
            elif j==2:
                res=a-b
            elif j==3:
                res=pow(a,b)
            else:
                res=a//b
            sendl(str(res))
            break
        j+=1

