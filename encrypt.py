import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from Crypto.Protocol.SecretSharing import Shamir
##Use AES algorithm in GCM mode with this key.
def encrypt_file(input_file, output_file, n=5, k=3):

    # Read file
    with open(input_file, "rb") as f:
        data = f.read()

    # Generate AES key
    key = AESGCM.generate_key(bit_length=256)
    ##AES-GCM encryption engine using that key(cipher txt object)
    aesgcm = AESGCM(key)

    # Generate nonce (Nonce = Number used once)Must be unique for every encryption 12bytes=96bits
    nonce = os.urandom(12)

    # Encrypt file
    ciphertext = aesgcm.encrypt(nonce, data, None)

    # Split AES key using Shamir
    shares = Shamir.split(k, n, key)

    # Save encrypted file (ONLY nonce + ciphertext)
    with open(output_file, "wb") as f:
        f.write(nonce)
        f.write(ciphertext)

    # Save shares to text files
    os.makedirs("shares", exist_ok=True)
    for idx, share in shares:
        with open(f"shares/share_{idx}.txt", "w") as s:
            s.write(f"{idx}:{share.hex()}")

    print("✅ File encrypted successfully.")
    print(f"AES key split into {n} shares (minimum {k} required).")