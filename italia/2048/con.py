from pwn import remote
import time

r = remote("2048.challs.olicyber.it", 10007)
r.log_level = 'error'

def sendl(s):
    r.sendline(str(s).encode())

# Mensajes iniciales
r.recvline()
r.recvline()

TOTAL = 2049
start = time.perf_counter()

for i in range(TOTAL):
    s = r.recv().decode()

    # Separar directamente:
    # SOMMA 10 20
    # PRODOTTO 3 7
    parts = s.split()

    op = parts[0]
    a = int(parts[1])
    b = int(parts[2])

    if op == "SOMMA":
        res = a + b
    elif op == "PRODOTTO":
        res = a * b
    elif op == "DIFFERENZA":
        res = a - b
    elif op == "POTENZA":
        res = pow(a, b)
    elif op == "DIVISIONE_INTERA":
        res = a // b
    else:
        raise ValueError(f"Operación desconocida: {op}")

    sendl(res)

    # Mostrar progreso y ETA cada 100
    done = i + 1

    if done % 100 == 0 or done >= TOTAL - 2:
        elapsed = time.perf_counter() - start
        speed = done / elapsed
        remaining = TOTAL - done
        eta = remaining / speed

        print(
            f"[{done}/{TOTAL}] "
            f"{speed:.2f} ops/s | "
            f"transcurrido: {elapsed:.2f}s | "
            f"ETA: {eta:.2f}s"
        )

r.close()
