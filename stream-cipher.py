##nurairene's part :)
##AM2408016653

import time
import os

##key scheduling algo
def rc4_ksa(key: bytes) -> list:
    """Key Scheduling Algorithm (KSA): Initializes and permutes the S-Box array."""
    S = list(range(256))
    j = 0
    key_length = len(key)
    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]  ##Swap elements in the file / in this algo, the thingies are shuffled like card decks!
    return S

##to generate keystream
def rc4_prga(S: list, length: int) -> bytes:
    """Pseudo-Random Generation Algorithm (PRGA): Generates the keystream."""
    S_box = list(S) ##Copy the state of it so original thing remains untouched
    i = j = 0
    keystream = []
    for _ in range(length):
        i = (i + 1) % 256
        j = (j + S_box[i]) % 256
        S_box[i], S_box[j] = S_box[j], S_box[i]  ##Swap elements
        t = (S_box[i] + S_box[j]) % 256
        keystream.append(S_box[t])
    return bytes(keystream)

##XOR XOR XOR XOR (in fnaf tune) - encrypt decrypt
def rc4_crypt(data: bytes, key: bytes) -> bytes:
    """XOR Mechanism: Encrypts or decrypts by XORing data with the keystream."""
    S_box = rc4_ksa(key)
    keystream = rc4_prga(S_box, len(data))
    return bytes(d ^ k for d, k in zip(data, keystream))


##==========================================================
##         BENCHMARKING MECHANISM FOR RC4 CIPHER
##==========================================================

def run_performance_test(filepath: str, key: bytes):
    """Reads a file, runs it through the cipher, and prints time metrics."""
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found. Please generate the test files first!")
        return

    ##1. Read file data as raw bytes
    with open(filepath, "rb") as f:
        raw_data = f.read()
    
    file_size_kb = len(raw_data) / 1024
    print(f"\n--- Testing File: {filepath} ({file_size_kb:.2f} KB) ---")

    ##2. Benchmark Encryption
    start_time = time.perf_counter()
    ciphertext = rc4_crypt(raw_data, key)
    end_time = time.perf_counter()
    
    enc_time = end_time - start_time
    ##Speed math: (Size in Bytes / 1024 / 1024) / time in seconds = MB/s
    enc_speed = (len(raw_data) / (1024 * 1024)) / enc_time if enc_time > 0 else 0
    print(f"  Encryption Time: {enc_time:.6f} seconds ({enc_speed:.2f} MB/s)")

    ##3. Benchmark Decryption
    start_time = time.perf_counter()
    decrypted_data = rc4_crypt(ciphertext, key)
    end_time = time.perf_counter()
    
    dec_time = end_time - start_time
    dec_speed = (len(raw_data) / (1024 * 1024)) / dec_time if dec_time > 0 else 0
    print(f"  Decryption Time: {dec_time:.6f} seconds ({dec_speed:.2f} MB/s)")

    ##4. Verification Check
    if raw_data == decrypted_data:
        print("  Integrity Check: SUCCESS (Decrypted data matches original exactly)")
    else:
        print("  Integrity Check: FAILED (Data corruption detected)")


##once file executed, this block will print out w results
if __name__ == "__main__":
    print("==================================================")
    print("   STREAM CIPHER PERFORMANCE BENCHMARK SUITE   ")
    print("==================================================")
    
    test_key = b"UPTM_Crypto_Key!" # 16-byte key
    
    ##hte target files to evaluate
    test_files = ["1kb-testfile.txt", "100kb-testfile.txt", "1mb-testfile.txt"]
    
    for file in test_files:
        run_performance_test(file, test_key)
        
    print("\n==================================================")