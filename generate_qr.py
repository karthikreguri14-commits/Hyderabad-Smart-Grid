import socket
import qrcode
import os

def get_local_ip():
    """Finds the local IP address of your Windows computer on the Wi-Fi network."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't even have to be reachable to get the interface IP
        s.connect(('10.254.254.254', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1' # Fallback to localhost
    finally:
        s.close()
    return IP

# 1. Get the exact URL that a phone on the same Wi-Fi needs to use
local_ip = get_local_ip()
port = 5000
url = f"http://{local_ip}:{port}"

print(f"Generating QR Code for Mobile Scanning...")
print(f"Network URL: {url}")

# 2. Generate the QR Code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

# 3. Create a Custom Cyberpunk colored QR image!
img = qr.make_image(fill_color="#00f2ff", back_color="#0a0b10")

# 4. Save to the desktop project folder
filename = "SmartGrid_QRCode.png"
img.save(filename)

print(f"Success! Saved to: {os.path.abspath(filename)}")
print(f"MAKE SURE YOUR SERVER IS RUNNING, then scan the image with your phone!")
