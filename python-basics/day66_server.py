import socket


def main():
    server = socket.socket()
    server.bind(("127.0.0.1", 8888))
    server.listen(5)
    print("服务端已启动，等待连接...")

    conn, addr = server.accept()
    print("客户端已连接:", addr)

    while True:
        data = conn.recv(1024)
        if not data:
            break
        text = data.decode("UTF-8")
        print(f"收到: {text}")
        conn.send(f"收到: {text}".encode("utf-8"))
    print("客户端已断开")
    conn.close()
    server.close()


if __name__ == "__main__":
    main()
