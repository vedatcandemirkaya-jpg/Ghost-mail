#!/usr/bin/env python3
import requests
import os
import time
from colorama import init, Fore, Style

init(autoreset=True)

TOKEN_FILE = os.path.expanduser("~/.ghost_token.txt")

def clear():
    os.system('clear')

def banner():
    clear()
    os.system('figlet -f big "VHGx777" 2>/dev/null || echo "VHGx777"')
    print(Fore.CYAN + "               HAYALET E-POSTA v1.0")
    print(Fore.YELLOW + "                    Geliştirici: VHG")
    print(Fore.MAGENTA + "==============================================")

def create_email():
    print(Fore.GREEN + "\n📧 Yeni hayalet e-posta oluşturuluyor...")
    try:
        r = requests.get('https://api.guerrillamail.com/ajax.php?f=get_email_address', timeout=10)
        data = r.json()
        email = data['email_addr']
        token = data['sid_token']
        print(Fore.CYAN + f"✅ E-posta: {email}")
        print(Fore.YELLOW + f"🔑 Token: {token}")
        with open(TOKEN_FILE, "w") as f:
            f.write(token)
    except Exception as e:
        print(Fore.RED + f"❌ Hata: {e}")
    input(Fore.WHITE + "\nDevam etmek için Enter'a bas...")

def check_inbox():
    try:
        with open(TOKEN_FILE, "r") as f:
            token = f.read().strip()
    except:
        print(Fore.RED + "⚠️ Önce bir e-posta oluşturun!")
        input(Fore.WHITE + "\nDevam etmek için Enter'a bas...")
        return

    print(Fore.BLUE + "\n📩 Gelen kutusu kontrol ediliyor...")
    try:
        r = requests.get(f'https://api.guerrillamail.com/ajax.php?f=get_email_list&offset=0&sid_token={token}', timeout=10)
        msgs = r.json()
        if 'list' in msgs and msgs['list']:
            for msg in msgs['list']:
                print(Fore.GREEN + f"  - {msg['mail_subject']} ({msg['mail_from']})")
        else:
            print(Fore.RED + "📭 Gelen kutusu boş.")
    except Exception as e:
        print(Fore.RED + f"❌ Hata: {e}")
    input(Fore.WHITE + "\nDevam etmek için Enter'a bas...")

def main():
    while True:
        banner()
        print(Fore.CYAN + "\n1) Yeni Hayalet E-posta Oluştur")
        print(Fore.CYAN + "2) Gelen Kutusunu Kontrol Et")
        print(Fore.RED + "3) Çıkış")
        print(Fore.MAGENTA + "==============================================")
        secim = input(Fore.WHITE + "Seçiminiz: ")

        if secim == "1":
            create_email()
        elif secim == "2":
            check_inbox()
        elif secim == "3":
            print(Fore.RED + "Çıkılıyor...")
            break
        else:
            print(Fore.RED + "Geçersiz seçim!")
            input(Fore.WHITE + "\nDevam etmek için Enter'a bas...")

if __name__ == "__main__":
    main()
