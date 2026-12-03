import socket

SERVER_IP = "192.168.0.100"   
PORT = 54321
FORMAT = "utf-8"

try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((SERVER_IP, PORT))
    print(f" Connected to Raspberry Pi (or server) at {SERVER_IP}:{PORT}")

    message = input(" Enter message to send: ")
    client_socket.send(message.encode(FORMAT))
    print(" Message sent successfully!")

except Exception as e:
    print(" Error:", e)

finally:
    client_socket.close()
    print(" Connection closed.")