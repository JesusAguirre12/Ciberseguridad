obf_bytes_heap=[105, 85, 98, 104, 56, 49, 33, 106, 42, 104, 110, 33, 0x00]

#el archivo de c solo procesa 12 bytes 

def hash_c(param_1):
    local_10 = 0x1505  # Semilla inicial 5381 (0x1505)
    
    for byte in param_1:
        if byte == 0x00: 
            break
        local_10 = (local_10*0x21+byte)&((1<<64)-1)
        
    if local_10 >= 0x8000000000000000: #manejar overflow igual que C
        local_10 -=0x10000000000000000
        
    return local_10

param_1 = bytes(obf_bytes_heap)
local_100 = hash_c(param_1)

print(f"Cadena en memoria: {param_1[:12]}")
print(f"Valor a ingresar (local_100): {local_100}")


#devuelve -3209081493549540382
#picoCTF{d0nt_trust_us3rs}