from pwn import remote
import socket
import time

r = remote("2048.challs.olicyber.it", 10007)
r.log_level = "error"

# Desactivar Nagle
r.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

r.recvline()
r.recvline()

TOTAL = 2048
start = time.perf_counter()

for i in range(TOTAL):
    data = r.recvuntil(b"\n")
    op, a, b = data.split()

    a = int(a)
    b = int(b)

    if op == b"SOMMA":
        res = a + b
    elif op == b"PRODOTTO":
        res = a * b
    elif op == b"DIFFERENZA":
        res = a - b
    elif op == b"POTENZA":
        res = a ** b
    elif op == b"DIVISIONE_INTERA":
        res = a // b

    r.sendline(str(res).encode())

    done = i + 1

    if done % 100 == 0:
        elapsed = time.perf_counter() - start
        speed = done / elapsed
        eta = (TOTAL - done) / speed

        print(
            f"[{done}/{TOTAL}] "
            f"{speed:.2f} ops/s | "
            f"ETA: {eta:.2f}s"
        )

r.interactive()
