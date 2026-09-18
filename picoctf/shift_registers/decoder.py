from Cryptodome.Util.number import bytes_to_long, long_to_bytes

output = "21c1b705764e4bfdafd01e0bfdbc38d5eadf92991cdd347064e37444e517d661cea9"

def steplfsr(lfsr):
    b7 = (lfsr >> 7) & 1
    b5 = (lfsr >> 5) & 1
    b4 = (lfsr >> 4) & 1
    b3 = (lfsr >> 3) & 1

    feedback = b7 ^ b5 ^ b4 ^ b3
    lfsr = (feedback << 7) | (lfsr >> 1)
    return lfsr

def test_byte(s, key):
    textb = bytes.fromhex(output)
    ks=key
    s=""
    for byte in textb:
        ks=steplfsr(ks)
        s+=chr(byte^ks)
    if("picoCTF{" in s):
        print(s)

for i in range(256):
    test_byte(output,i)