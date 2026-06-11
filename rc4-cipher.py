##testing file, look at stream-cipher.py for the actual implementation & testing benchmark.
##i actually dont know how to pull this out of the commit ;v;'
##sorry

def rc4_ksa(key: bytes) -> list:
    """Key Scheduling Algorithm (KSA): Initializes and permutes the S-Box array."""
    S = list(range(256))
    j = 0
    key_length = len(key)
    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def rc4_prga(S: list, length: int) -> bytes:
    """Pseudo-Random Generation Algorithm (PRGA): Generates the keystream."""
    S_box = list(S)
    i = j = 0
    keystream = []
    for _ in range(length):
        i = (i + 1) % 256
        j = (j + S_box[i]) % 256
        S_box[i], S_box[j] = S_box[j], S_box[i]
        t = (S_box[i] + S_box[j]) % 256
        keystream.append(S_box[t])
    return bytes(keystream)

def rc4_crypt(data: bytes, key: bytes) -> bytes:
    """XOR Mechanism: Encrypts or decrypts by XORing data with the keystream."""
    S_box = rc4_ksa(key)
    keystream = rc4_prga(S_box, len(data))
    return bytes(d ^ k for d, k in zip(data, keystream))