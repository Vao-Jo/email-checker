import requests
from tabulate import tabulate

BASE_URL = "https://leakcheck.io/api/public"

def check_email(email):
    try:
        r = requests.get(BASE_URL, params={"check": email}, timeout=10)
        if r.status_code != 200:
            print(f"[ERROR] HTTP {r.status_code}")
            return
        
        data = r.json()
        if not data.get("found"):
            print(f"\n[AMAN] {email} tidak ditemukan di database publik.")
            return

        table_data = [[i+1, src] for i, src in enumerate(data['sources'])]
        print(f"\n[BOCOR] {email} ditemukan di {len(data['sources'])} sumber:\n")
        print(tabulate(table_data, headers=["No", "Sumber Kebocoran"], tablefmt="grid"))
    except Exception as e:
        print(f"[ERROR] {e}")

if __name__ == "__main__":
    email = input("Masukkan email yang ingin dicek: ").strip()
    if not email:
        print("Email tidak boleh kosong!")
    else:
        check_email(email)
