import socket, ast

HOST = "verbal-sleep.picoctf.net"
PORT = 60930

with socket.create_connection((HOST, PORT)) as s:
    data = b""
    while True:
        chunk = s.recv(4096)
        if not chunk:
            break
        data += chunk
    text = data.decode("utf-8").strip()
    hex_list = ast.literal_eval(text)

def reverse(t):
    i = 0
    tmp = []
    while i < len(t):
        k = len(t[i]) - 1
        if isinstance(t[i][0], str):
            tmp.append(t[i][0])
        if k != 0 and isinstance(t[i][k], str):
            tmp.append(t[i][k])
        i += 1
    return tmp

res = []
res = reverse(hex_list)
print(res)

char_res = ""
i = 0
while i < len(res):
   he = int(res[i][2:], 16)
   char_res += chr(he)
   i += 1

print(char_res)