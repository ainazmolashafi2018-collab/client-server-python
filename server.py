import socket
import struct


# این تابع کمک می‌کند دقیقاً به تعداد بایت‌هایی که می‌خواهیم دریافت کنیم
# داده بخوانیم؛ چون ممکن است recv همه بایت‌ها را یک‌باره برنگرداند
def recv_exact(conn, n):
    data = b""

    while len(data) < n:
        chunk = conn.recv(n - len(data))

        if not chunk:
            return None

        data += chunk

    return data


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(("127.0.0.1", 9001))
server_socket.listen()

conn, addr = server_socket.accept()

while True:

    # هدر همیشه ۵ بایت است: یک بایت Type و چهار بایت Length
    # با recv_exact مطمئن می‌شویم تمام ۵ بایت هدر دریافت شده است
    header = recv_exact(conn, 5)

    if header is None:
        break

    # اطلاعات هدر را می‌خوانیم تا نوع پیام و طول آن مشخص شود
    msg_type, length = struct.unpack("!BI", header)

    # به اندازه طولی که در هدر مشخص شده، پیام را دریافت می‌کنیم
    data = recv_exact(conn, length)

    if data is None:
        break

    # بعد از دریافت کامل پیام، آن را به متن تبدیل می‌کنیم
    message = data.decode("utf-8")

    print(message)


conn.close()
server_socket.close()
