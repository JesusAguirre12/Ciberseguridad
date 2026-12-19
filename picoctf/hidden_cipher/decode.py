s="235a201d702015483b1d412b265d3313501f0c072d135f0d2002302d50403506204152152e"
s=bytes.fromhex(s)

key=b"S3Cr3t"

flag=bytes([b^key[i%6] for i,b in enumerate(s)])
print(flag.decode())