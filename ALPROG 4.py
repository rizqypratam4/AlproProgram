import os

riwayat_akhir = []
saldo = 0
PIN = "123456"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def format(angka):
    return "Rp {:,}".format(angka).replace(",", ".")
    
def Login():
    print("=" * 30)
    print("    ATM SUKSES    ")
    print("=" * 30)
    while True:
        pin = input("Masukkan PIN Atm anda : ")
        if pin == PIN:
            print("PIN benar, akses diterima.")
            break
        else:
            print("PIN salah, coba lagi.")


def simpan_riwayat(aktivitas):

    riwayat_akhir.append(aktivitas)

def riwayat_akhir():
    clear_screen()
    print("="*40)
    print("      RIWAYAT TRANSAKSI ANDA      ")
    print("="*40)
    
    if not riwayat_akhir:
        print("Tidak ada aktivitas terekam.")
    else:
        for idx, log in enumerate(riwayat_akhir, 1):
            print(f"{idx}. {log}")
            
    print("-" * 40)
    print(f"Saldo Akhir: {format(saldo)}")
    print("="*40)
    print("Program Selesai.")
    exit() 

def konfirmasi_lanjut():
    print("\n")
    tanya = input("Lanjut Transaksi Lain? (y/n): ").lower()
    if tanya == 'y':
        return 
    else:
        riwayat_akhir( )

def cek_saldo():
    print(f"\n Saldo anda saat ini: {format(saldo)}")
    simpan_riwayat(f" Saldo posisi {format(saldo)}")

def setor_tunai():
    global saldo
    try:
        nominal = int(input("Masukkan Jumlah Setoran: Rp "))
        saldo = saldo + nominal
        print(f"[SUKSES] Setor {format(nominal)} berhasil.")
        simpan_riwayat(f"[SETOR] + {format(nominal)}")
    except ValueError:
        print("Input error harus angka.")

def tarik_tunai():

    global saldo
    try:
        nominal = int(input("Masukkan Nominal Tarik: Rp "))
        saldo = saldo - nominal 
        print(f"Penarikan {format(nominal)} berhasil.")
        simpan_riwayat(f"[TARIK] - {format(nominal)}")
    except ValueError:
        print("Input error harus angka.")

def main():
    clear_screen()
    Login()

    while True:
        clear_screen()
        print("\n===Menu Utama===")
        print("1. Cek Saldo")
        print("2. Setor Tunai")
        print("3. Tarik Tunai")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            cek_saldo()
        elif pilihan == "2":
            setor_tunai()
        elif pilihan == "3":
            tarik_tunai()
        elif pilihan == "4":
            riwayat_akhir()
        else:
            print("Pilihan tidak valid, silakan coba lagi.")
            input("Tekan Enter Untuk Kembali...")

if __name__ == "__main__":
    main()