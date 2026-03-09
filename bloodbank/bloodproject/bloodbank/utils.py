import socket
import os
import sys

def display_network_urls():
    # Only run in the main thread (avoid double run with autoreloader)
    if os.environ.get('RUN_MAIN') == 'true':
        try:
            # Get local IP address
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
            
            print("\n" + "="*50)
            print("  BLOOD BANK MANAGEMENT SYSTEM IS READY!")
            print("="*50)
            print(f"  Laptop: http://127.0.0.1:8000")
            print(f"  Phone:  http://{local_ip}:8000")
            print("="*50 + "\n")
        except Exception:
            # Fallback if no network
            print("\n" + "="*50)
            print("  Laptop: http://127.0.0.1:8000")
            print("="*50 + "\n")
