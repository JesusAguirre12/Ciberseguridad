import socket
import time

HOST = "2048.challs.olicyber.it"
PORT = 10007
TOTAL = 2049

s = socket.create_connection((HOST, PORT))
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

buffer = b""

def recvline():
    global buffer

    while b"\n" not in buffer:
        data = s.recv(4096)
        if not data:
            raise ConnectionError("Servidor cerró la conexión")
        buffer += data

    line, buffer = buffer.split(b"\n", 1)
    return line.decode()

def sendline(x):
    s.sendall(str(x).encode() + b"\n")


# Mensajes iniciales
recvline()
recvline()

start = time.perf_counter()

for i in range(TOTAL):

    text = recvline()

    parts = text.split()
    op = parts[0]
    a = int(parts[1])
    b = int(parts[2])

    if op == "SOMMA":
        result = a + b

    elif op == "PRODOTTO":
        result = a * b

    elif op == "DIFFERENZA":
        result = a - b

    elif op == "POTENZA":
        result = pow(a, b)

    elif op == "DIVISIONE_INTERA":
        result = a // b

    else:
        raise ValueError(f"Operación desconocida: {op}")

    sendline(result)

    done = i + 1

    # Actualizar cada 100 operaciones
    if done % 100 == 0 or done == TOTAL:

        elapsed = time.perf_counter() - start
        per_operation = elapsed / done
        remaining = TOTAL - done
        eta = per_operation * remaining

        print(
            f"[{done}/{TOTAL}] "
            f"{elapsed:.2f}s transcurridos | "
            f"{per_operation:.4f}s/op | "
            f"ETA: {eta:.2f}s"
        )

s.close()
