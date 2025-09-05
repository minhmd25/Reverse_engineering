from Crypto.Cipher import AES
enc_hex = "8f 2c 45 91 7a 6b 12 88 3d e7 94 55 c2 81 47 93 76 29 f4 18 ad 52 35 69 87 b1 43 75 28 9c 64 a8"

key = b"MySecretKey12345"
IV = b"1234567890123456"

ciphertext = bytes.fromhex(enc_hex)

cipher = AES.new(key, AES.MODE_CBC, IV)
pt = cipher.decrypt(ciphertext)

a = 12
a = a << 2

print(a)

print(pt.hex())
