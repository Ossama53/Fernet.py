from cryptography.fernet import Fernet

key = Fernet.generate_key()
print("key:", key)

with open("test.avif", "rb") as f:
    data = f.read()

fernet = Fernet(key)
encrypted_data = fernet.encrypt(data)
with open("test.avif", "wb") as f:
    f.write(encrypted_data)

print("It's encrypted!")

# key = b'TCpFbyNjbyVFWlsQZG0R04ljY3PMYlrnA0R0o5pwPsI='

# with open("test.avif", "rb") as f:
#     encrypted_data = f.read()

# fernet = Fernet(key)
# decrypted_data = fernet.decrypt(encrypted_data)

# # رجّعه لصيغته الأصلية
# with open("test.avif", "wb") as f:
#     f.write(decrypted_data)

# print("Decrypted successfully")