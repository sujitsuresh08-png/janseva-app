#!/usr/bin/env python3
"""
Get Your Public IP Address for MongoDB Atlas
"""

import requests

def get_public_ip():
    """Get the public IP address"""
    try:
        response = requests.get("https://ipinfo.io/ip", timeout=10)
        if response.status_code == 200:
            ip = response.text.strip()
            print(f"✅ Your public IP address: {ip}")
            print(f"\n📋 Add this IP to MongoDB Atlas Network Access:")
            print(f"   IP Address: {ip}")
            print(f"   Comment: Development Machine")
            print(f"\n🔗 MongoDB Atlas Dashboard: https://cloud.mongodb.com/")
            print(f"   Go to: Network Access → Add IP Address")
            return ip
        else:
            print("❌ Could not get IP address")
            return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    print("🌐 Getting your public IP address...")
    get_public_ip()
