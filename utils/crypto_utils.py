import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from utils.sss_utils import (
    generate_aes_key,
    split_key_with_qr,
    reconstruct_key_from_files
)

os.makedirs("shares", exist_ok=True)


# -------------------- ENCRYPT -------------------- #
def encrypt_file(input_file, output_file, n=5, k=3):
    with open(input_file, "rb") as f:
        data = f.read()

    aes_key = generate_aes_key()   # 16 bytes
    aesgcm = AESGCM(aes_key)

    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, data, None)

    # Save nonce + ciphertext
    with open(output_file, "wb") as f:
        f.write(nonce + ciphertext)

    # Split AES key
    split_key_with_qr(aes_key, n=n, k=k)


# -------------------- DECRYPT -------------------- #
def decrypt_file(encrypted_file, output_file, share_files):
    if len(share_files) < 3:
        raise ValueError("At least 3 shares required.")

    aes_key = reconstruct_key_from_files(share_files)

    with open(encrypted_file, "rb") as f:
        data = f.read()

    nonce = data[:12]
    ciphertext = data[12:]

    aesgcm = AESGCM(aes_key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    with open(output_file, "wb") as f:
        f.write(plaintext)
