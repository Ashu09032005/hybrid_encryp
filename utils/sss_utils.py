import os
import qrcode
import cv2
from Crypto.Protocol.SecretSharing import Shamir


# ---------------- AES KEY GENERATION ---------------- #
def generate_aes_key():
    """
    Generate 128-bit AES key (16 bytes)
    Required because PyCryptodome Shamir supports 16-byte secrets.
    """
    return os.urandom(16)


# ---------------- SPLIT KEY ---------------- #
def split_key_with_qr(secret, n=5, k=3, folder="shares", prefix="demo_key"):
    """
    Split AES key using Shamir Secret Sharing.
    Save both TXT and QR shares.
    """

    os.makedirs(folder, exist_ok=True)

    # Shamir requires 16-byte secret
    shares = Shamir.split(k, n, secret)

    for idx, (i, share) in enumerate(shares, 1):
        share_hex = share.hex()
        share_text = f"{i}:{share_hex}"

        # Save TXT share
        txt_path = os.path.join(folder, f"{prefix}_{idx}.txt")
        with open(txt_path, "w") as f:
            f.write(share_text)

        # Save QR share (PNG)
        img_path = os.path.join(folder, f"{prefix}_{idx}.png")
        qrcode.make(share_text).save(img_path)

    return shares


# ---------------- RECONSTRUCT KEY ---------------- #
def reconstruct_key_from_files(files):
    """
    Reconstruct AES key from TXT or PNG QR shares.
    Uses OpenCV QRCodeDetector (no external DLL required).
    """

    shares = []
    qr_detector = cv2.QRCodeDetector()

    for fpath in files:

        # -------- TXT FILE --------
        if fpath.lower().endswith(".txt"):
            with open(fpath, "r") as f:
                data = f.read().strip()

        # -------- PNG QR FILE --------
        elif fpath.lower().endswith(".png"):
            img = cv2.imread(fpath)

            if img is None:
                raise ValueError(f"Cannot read image: {fpath}")

            data, bbox, _ = qr_detector.detectAndDecode(img)

            if not data:
                raise ValueError(f"No QR data found in {fpath}")

        else:
            raise ValueError("Unsupported share file type. Use .txt or .png")

        idx, hexshare = data.split(":")
        share_bytes = bytes.fromhex(hexshare)
        shares.append((int(idx), share_bytes))

    return Shamir.combine(shares)
