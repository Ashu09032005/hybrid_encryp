import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes

def encrypt_file(input_file, output_file, public_key_file):
    # Read file contents    
    data = open(input_file, "rb").read()

    # Generate AES key and nonce
    key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)

    # Encrypt data
    ciphertext = aesgcm.encrypt(nonce, data, None)

    # Load RSA public key
    public_key = serialization.load_pem_public_key(open(public_key_file, "rb").read())

    # Encrypt AES key using RSA
    enc_key = public_key.encrypt(
        key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # Write encrypted file
    with open(output_file, "wb") as f:
        f.write(len(enc_key).to_bytes(2, "big"))
        f.write(enc_key)
        f.write(nonce)
        f.write(ciphertext)

    print(f"✅ File '{input_file}' encrypted successfully → '{output_file}'")

if __name__ == "__main__":
    encrypt_file("samples/test.txt", "samples/output.enc", "keys/public_key.pem")
    

