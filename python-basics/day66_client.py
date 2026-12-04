import socket


def main():
    client = socket.socket()
    client.connect(("127.0.0.1", 8888))

    messages = ["你好，我是客户端", "第二条消息", "第三条消息"]
    for message in messages:
        client.send(message.encode("UTF-8"))
        recv_data = client.recv(1024).decode("UTF-8")
        print(recv_data)

    client.close()


if __name__ == "__main__":
    main()
