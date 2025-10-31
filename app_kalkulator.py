def app_penjumlahan():
    print("=== SELAMAT DATANG DI APP PENJUMLAHAN ===")
    try:
        angka1 = int(input("Masukkan Angka1: "))
        angka2 = int(input("Masukkan Angka2: "))
        penjumalahan = angka1 + angka2
        print("Total Penjumlahan Adalah:", penjumalahan)
    except:
        print("DATA YANG ANDA INPUT HARUS ANGKA!!!!")
        

def app_pengurangan():
    print("=== SELAMAT DATANG DI APP PENGURANGAN ===")
    try:
        angka1 = int(input("Masukkan Angka1: "))
        angka2 = int(input("Masukkan Angka2: "))
        pengurangan = angka1 + angka2
        print("Total Pengurangan Adalah:", pengurangan)
    # input("Tekan Enter Untuk Melanjutkan Program Kalkulator")
    except:
       print("DATA YANG ANDA INPUT HARUS ANGKA!!!!")
    
def app_perkalian():
    print("=== SELAMAT DATANG DI APP PERKALIAN ===")
    try:
        angka1 = int(input("Masukkan Angka1: "))
        angka2 = int(input("Masukkan Angka2: "))
        perkalian = angka1 * angka2
        print("Total Perkalian Adalah:", perkalian)
    except:
    # input("Tekan Enter Untuk Melanjutkan Program Kalkulator")
        print("=== PROGRAM SELESAI ===")
    
def app_pembagian():
    print("=== SELAMAT DATANG DI APP PEMBAGIAN ===")
    try:
        angka1 = int(input("Masukkan Angka1: "))
        angka2 = int(input("Masukkan Angka2: "))
        pembagian = angka1 / angka2
        print("Total Pembagian Adalah:", int(pembagian))
    except:
    # input("Tekan Enter Untuk Melanjutkan Program Kalkulator")
        print("=== PROGRAM SELESAI ===")

def user_confirmation():
    while True:
        konfirmasi = input("Apakah ingin melanjutkan program? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            return True
        elif konfirmasi == "N":
            print("=== PROGRAM SELESAI ===")
            return False
        else:
            print("Input tidak valid! Harus Y atau N.")
        
def app_menu():
    
    while True:
        print("=== SELAMAT DATANG DI PROGRAM KALKULATOR SEDERHANA")
        print("1. Penjumlahan")
        print("2. Pengurangan")
        print("3. Perkalian")
        print("4. Pembagian")
        print("5. Keluar")
        
        try:
            pilihan = int(input("Masukkan pilihan anda: "))
            if pilihan == 1:
                app_penjumlahan()
            elif pilihan == 2:
                app_pengurangan()
            elif pilihan == 3:
                app_perkalian()
            elif pilihan == 4:
                app_pembagian()
            elif pilihan == 5:
                print("=== PROGRAM SELESAI ===")
                break
            else:
                print("Hanya Boleh input angka 1 - 5 saja")
                continue
        except ValueError:
            print("HANYA BOLEH MEMASUKKAN ANGKA!!!")
            continue
        
        
        if not user_confirmation():
            break
        
app_menu()