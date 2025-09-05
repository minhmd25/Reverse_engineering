
enc_database = bytes.fromhex("17 23 09 3f 39 28 3f 2e 11 3f 23 6b 68 69 6e 6f")

plain = bytes(b ^ 0x5A for b in enc_database)

print(plain)
print(plain.decode("utf-8"))

enc_api = bytes.fromhex("6b 68 69 6e 6f 6c 6d 62 63 6a 6b 68 69 6e 6f 6c")
plain_api = bytes(b ^ 0x5A for b in enc_api)
print(plain_api.decode())