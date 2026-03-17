import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
import string

class CustomEncryptor:
    def __init__(self):
        self.key = None
        self.file_content = None
        self.file_path = None
        self.alphabet = string.ascii_lowercase
        self.substitution_alphabet = None

    def open_file(self):
        self.file_path = filedialog.askopenfilename(title="Select a text file", filetypes=[("Text files", "*.txt")])
        if self.file_path:
            with open(self.file_path, 'r') as file:
                self.file_content = file.read()  # Store the content of the file
            print(f"File ---->'{self.file_path}'<---- successfully loaded.")

    def save_Key(self, key_var):
        self.key = key_var.get()
        if self.key:
            print(f"Key: {self.key}")
            self.substitution_alphabet = self.create_substitution_alphabet()  # set substitution alphabet after key is saved
            print(f"Substitution Alphabet: {self.substitution_alphabet}")
        else:
            print("No key entered!")

    def create_substitution_alphabet(self):
        unique_key_chars = []
        for char in self.key:
            if char not in unique_key_chars:
                unique_key_chars.append(char)

        remaining_chars = [char for char in self.alphabet if char not in unique_key_chars]

        substitution_alphabet = ''.join(unique_key_chars) + ''.join(remaining_chars)
        return substitution_alphabet

    def substitute(self, data, reverse=False):

        if reverse:
            substitution_map = {self.substitution_alphabet[i]: self.alphabet[i] for i in range(len(self.alphabet))}
        else:
            substitution_map = {self.alphabet[i]: self.substitution_alphabet[i] for i in range(len(self.alphabet))}

        return ''.join(substitution_map.get(ch, ch) for ch in data)

    def shift(self, text, reverse=False):

        shifted_text = []
        for i, char in enumerate(text):
            if char in self.alphabet:
                shift_value = (i + 1) % len(self.alphabet)  # shift value adds 1 for each character
                if reverse:
                    shifted_char = self.alphabet[(self.alphabet.index(char) - shift_value) % len(self.alphabet)]
                else:
                    shifted_char = self.alphabet[(self.alphabet.index(char) + shift_value) % len(self.alphabet)]
                shifted_text.append(shifted_char)
            else:
                shifted_text.append(char)  # nonalphabetic characters dont change
        return ''.join(shifted_text)

    def transpose(self, text, block_size=4, reverse=False):

        blocks = [text[i:i+block_size] for i in range(0, len(text), block_size)]
        transposed_blocks = []
        
        # Swap adjacent blocks
        if reverse:
            for i in range(0, len(blocks), 2):
                if i + 1 < len(blocks):
                    transposed_blocks.append(blocks[i+1])  # swap back the block
                transposed_blocks.append(blocks[i])
        else:
            for i in range(0, len(blocks), 2):
                if i + 1 < len(blocks):
                    transposed_blocks.append(blocks[i+1])
                transposed_blocks.append(blocks[i])

        return ''.join(transposed_blocks)

    def encrypt(self, data):
        # Substitution
        substituted_text = self.substitute(data)

        # Shifting
        shifted_text = self.shift(substituted_text)

        # Transposition
        transposed_text = self.transpose(shifted_text)

        return transposed_text

    def decrypt(self, data):
        # Inverse Transposition
        transposed_text = self.transpose(data, reverse=True)

        # Inverse Shifting
        shifted_text = self.shift(transposed_text, reverse=True)

        # Inverse Substitution
        original_text = self.substitute(shifted_text, reverse=True)

        return original_text

    def encrypt_and_save_file(self):
        if self.file_content:
            if not self.substitution_alphabet:
                messagebox.showerror("Error", "Please enter a key before encrypting.")
                return

            encrypted_content = self.encrypt(self.file_content)  # Encrypt the content

            save_path = filedialog.asksaveasfilename(title="Save Encrypted File As", defaultextension=".txt", filetypes=[("Text files", "*.txt")])
            if save_path:
                try:
                    with open(save_path, 'w') as encrypted_file:
                        encrypted_file.write(encrypted_content)
                    messagebox.showinfo("Success", f"Encrypted file saved successfully at '{save_path}'")
                except Exception as e:
                    messagebox.showerror("Error", f"An error occurred while saving the encrypted file: {e}")
            else:
                print("Save operation was cancelled")

    def decrypt_and_save_file(self):
        if self.file_content:
            if not self.substitution_alphabet:
                messagebox.showerror("Error", "Please enter a key before decrypting.")
                return

            decrypted_content = self.decrypt(self.file_content)

            save_path = filedialog.asksaveasfilename(title="Save Decrypted File As", defaultextension=".txt", filetypes=[("Text files", "*.txt")])
            if save_path:
                try:
                    with open(save_path, 'w') as decrypted_file:
                        decrypted_file.write(decrypted_content)
                    messagebox.showinfo("Success", f"Decrypted file saved successfully at '{save_path}'")
                except Exception as e:
                    messagebox.showerror("Error", f"An error occurred while saving the decrypted file: {e}")
            else:
                print("Save operation was cancelled")


def encrypt_loadFile_SaveKey():
    encryptor.open_file()
    encryptor.save_Key(encrypt_entryKeyStr)

def decrypt_loadFile_SaveKey():
    decryptor.open_file()
    decryptor.save_Key(decrypt_entryKeyStr)

# Window setup
window = tk.Tk()
window.title('Secure Messages')
window.geometry('400x600')

# Encryption Section
encrypt_label = ttk.Label(master=window, text='Encrypt Text File', font='Calibri 24')
encrypt_label.pack()

input_frame = ttk.Frame(master=window)
encryptor = CustomEncryptor()

encrypt_entryKeyStr = tk.StringVar()
encrypt_key_entry = ttk.Entry(master=input_frame, textvariable=encrypt_entryKeyStr, show='*')
encrypt_load_button = ttk.Button(master=input_frame, text='Load File & Save Key', command=encrypt_loadFile_SaveKey)
encrypt_save_button = tk.Button(master=input_frame, text="Encrypt & Save to New File", command=encryptor.encrypt_and_save_file)

encrypt_key_label = ttk.Label(master=input_frame, text='Type Passkey')

encrypt_key_label.pack()
encrypt_key_entry.pack(pady=10)
encrypt_load_button.pack(side='left', padx=10)
encrypt_save_button.pack(side='left')
input_frame.pack(pady=10)

# Decryption Section
decrypt_label = ttk.Label(master=window, text='Decrypt Text File', font='Calibri 24')
decrypt_label.pack()
input_frame = ttk.Frame(master=window)
decryptor = CustomEncryptor()

decrypt_entryKeyStr = tk.StringVar()
decrypt_key_entry = ttk.Entry(master=input_frame, textvariable=decrypt_entryKeyStr, show='*')
decrypt_load_button = ttk.Button(master=input_frame, text='Load File & Save Key', command=decrypt_loadFile_SaveKey)
decrypt_save_button = tk.Button(master=input_frame, text="Decrypt & Save to New File", command=decryptor.decrypt_and_save_file)
passkey_label = ttk.Label(master=input_frame, text='Type passkey')

passkey_label.pack()
decrypt_key_entry.pack(pady=10)
decrypt_load_button.pack(side='left', padx=10)
decrypt_save_button.pack(side='left')
input_frame.pack(pady=10)


# Run
window.mainloop()