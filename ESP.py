from  machine import Pin
import network
import socket

# Built-in LED (usually GPIO2)
led = Pin(2, Pin.OUT)

# Connect to Wi-Fi
ssid = "Sameer5G"
password = "vansharsheeta@1"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, password)

print("Connecting to WiFi...")
while not wifi.isconnected():
    pass

ip = wifi.ifconfig()[0]
print("Connected!")
print("ESP32 IP Address:", ip)

# Create web server
addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
s = socket.socket()
s.bind(addr)
s.listen(1)

print("Web server running...")

while True:
    cl, addr = s.accept()
    print('Client connected from', addr)

    request = cl.recv(1024).decode()

    if '/on' in request:
        led.on()

    if '/off' in request:
        led.off()

    html = """
    <html>
    <head>
        <title>ESP32 LED Control</title>
    </head>
    <body>
        <h1>ESP32 LED Control</h1>
        <p><a href="/on"><button>LED ON</button></a></p>
        <p><a href="/off"><button>LED OFF</button></a></p>
    </body>
    </html>
    """

    cl.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    cl.send(html)
    cl.close()