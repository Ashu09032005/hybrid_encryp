from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from Crypto.Protocol.SecretSharing import Shamir
import cv2
from pyzbar.pyzbar import decode


def read_qr_share(image_path):
    img = cv2.imread(image_path)
    decoded = decode(img)

    if not decoded:
        raise ValueError(f"No QR data found in {image_path}")

    # QR stores text like: 1:4fa2c19d...
    text = decoded[0].data.decode("utf-8")
    index, hex_data = text.split(":")
    return (int(index), bytes.fromhex(hex_data))


def reconstruct_key(share_files):
    shares = []

    for file in share_files:
        shares.append(read_qr_share(file))

    key = Shamir.combine(shares)
    return key


def decrypt_file(encrypted_file, output_file, share_files):
    key = reconstruct_key(share_files)

    with open(encrypted_file, "rb") as f:
        data = f.read()

    nonce = data[:12]
    ciphertext = data[12:]

    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    with open(output_file, "wb") as f:
        f.write(plaintext)

    print(f"✅ File decrypted successfully → {output_file}")
