# SIMULASI ATM SEDERHANA

# Data akun
pin = "1234"
saldo = 1000000
percobaan = 0
terkunci = False
riwayat = []

def login():
    global percobaan, terkunci
    if terkunci:
        print("Akun terkunci karena salah PIN 3x")
        return False

    while percobaan < 3:
        input_pin = input("Masukkan PIN: ")
        if input_pin == pin:
            print("Login berhasil\n")
            return True
        else:
            percobaan += 1
            print(f"PIN salah ({percobaan}/3)")

    terkunci = True
    print("Akun terkunci!\n")
    return False

def menu():
    global saldo
    while True:
        print("""
=== MENU ATM ===
1. Cek Saldo
2. Setor Tunai
3. Tarik Tunai
4. Riwayat Transaksi
5. Logout
================
""")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            print(f"Saldo Anda: Rp {saldo}\n")

        elif pilih == "2":
            setor = int(input("Masukkan nominal setor: "))
            saldo += setor
            riwayat.append(f"Setor Rp {setor}")
            print("Setor berhasil\n")

        elif pilih == "3":
            tarik = int(input("Masukkan nominal tarik: "))
            if tarik > saldo:
                print("Saldo tidak cukup\n")
            else:
                saldo -= tarik
                riwayat.append(f"Tarik Rp {tarik}")
                print("Tarik tunai berhasil\n")

        elif pilih == "4":
            print("\n=== RIWAYAT TRANSAKSI ===")
            if len(riwayat) == 0:
                print("Belum ada transaksi")
            else:
                for r in riwayat:
                    print(r)
            print()

        elif pilih == "5":
            print("Logout...\n")
            break

        else:
            print("Menu tidak valid\n")

# Program utama
print("=== SELAMAT DATANG DI ATM ===\n")
if login():
    menu()

print("Terima kasih telah menggunakan ATM")
