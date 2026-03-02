#!/usr/bin/env python3
"""
Simple HTTP Server for AB-730 Quiz Application
Run this script and open http://localhost:8000 in your browser
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 8000
DIRECTORY = Path(__file__).parent

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)

    def log_message(self, format, *args):
        print(format % args)

if __name__ == "__main__":
    os.chdir(DIRECTORY)
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"✅ Quiz Server is running!")
        print(f"📍 Open your browser and go to: {url}")
        print(f"📁 Serving files from: {DIRECTORY}")
        print(f"⌛ Press Ctrl+C to stop the server")
        print()
        
        try:
            # Try to open browser automatically
            webbrowser.open(url)
        except:
            print(f"⚠️  Could not open browser automatically.")
            print(f"   Please open {url} manually in your browser.")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n👋 Server stopped.")
