import tkinter as tk
from tkinter import filedialog, messagebox
from utils.crypto_utils import encrypt_file, decrypt_file

root = tk.Tk()
root.title("Hybrid Encryption Suite")
root.geometry("600x400")
root.config(bg="#1e1e2f")

FONT_TITLE = ("Consolas", 20, "bold")
FONT_BODY = ("Consolas", 12)


def gui_encrypt():
    infile = filedialog.askopenfilename(title="Select File to Encrypt")
    if not infile:
        return

    outfile = filedialog.asksaveasfilename(
        defaultextension=".enc",
        filetypes=[("Encrypted Files", "*.enc")]
    )
    if not outfile:
        return

    try:
        encrypt_file(infile, outfile)
        messagebox.showinfo(
            "Success",
            "File encrypted successfully!\n\n"
            "AES key split into 5 shares.\n"
            "Any 3 required for decryption.\n"
            "Shares saved in 'shares/' folder."
        )
    except Exception as e:
        messagebox.showerror("Error", f"Encryption failed:\n{str(e)}")


def gui_decrypt():
    infile = filedialog.askopenfilename(
        title="Select Encrypted File",
        filetypes=[("Encrypted Files", "*.enc")]
    )
    if not infile:
        return

    outfile = filedialog.asksaveasfilename(
        defaultextension=".dec"
    )
    if not outfile:
        return

    share_files = filedialog.askopenfilenames(
        title="Select at least 3 Share Files (TXT or QR)",
        filetypes=[("Share Files", "*.txt *.png")]
    )

    if len(share_files) < 3:
        messagebox.showwarning("Warning", "Select at least 3 share files.")
        return

    try:
        decrypt_file(infile, outfile, share_files)
        messagebox.showinfo("Success", "File decrypted successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Decryption failed:\n{str(e)}")


frame = tk.Frame(root, bg="#25253a")
frame.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame, text="Hybrid Encryption Suite",
         font=FONT_TITLE, fg="#00ffcc", bg="#25253a").pack(pady=20)

tk.Button(frame, text="Encrypt File",
          font=FONT_BODY, width=25,
          command=gui_encrypt).pack(pady=10)

tk.Button(frame, text="Decrypt File",
          font=FONT_BODY, width=25,
          command=gui_decrypt).pack(pady=10)

tk.Button(frame, text="Exit",
          font=FONT_BODY, width=25,
          command=root.destroy).pack(pady=10)

root.mainloop()
