import socket
import struct

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(("127.0.0.1", 9001))

message: str = input("Enter a message to send: ")

# پیام اول را به بایت تبدیل می‌کنیم
data1 = (message + "1").encode("utf-8")

# هدر ۵ بایتی است: یک بایت برای Type و چهار بایت برای Length
# ! یعنی ترتیب بایت‌ها شبکه‌ای، B یعنی یک بایت و I یعنی چهار بایت
header1 = struct.pack("!BI", 1, len(data1))

# اول هدر و بعد خود پیام را می‌فرستیم
client_socket.sendall(header1)
client_socket.sendall(data1)


# پیام دوم را هم به همین روش می‌فرستیم
data2 = (message + "2").encode("utf-8")
header2 = struct.pack("!BI", 1, len(data2))

client_socket.sendall(header2)
client_socket.sendall(data2)

client_socket.close()
