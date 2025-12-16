from database import load_data, save_data
def input_angka(angka):
    return f"{angka:,}".replace(",",".")
def tampilkan_barang():
    print("\n=== Daftar Barang ===")
    data = load_data()
    if data == []:
        print("Gudang kosong bos")
    else:
        for i, item in enumerate(data,start=1):
            harga_rp = f"Rp {input_angka(item['harga'])}"
            print(f"{i}. {item['nama']} | Stok: {item ['stok']} | Harga: {harga_rp}")

def filter_input(promt):
    return int ("".join(filter(str.isdigit,input(promt))))

def tambah_barang_baru():
    print("\n---Tambah Barang Baru---")
    data_sekarang = load_data()
    
    nama = input("Nama Barang : ")
    stok = int(input("stok    :"))
    harga=filter_input("Harga :")
    
    barang_baru = {
        "nama": nama,
        "stok": stok,
        "harga": harga
    }
    
    data_sekarang.append(barang_baru)
    
    save_data(data_sekarang)
    print("Berhasil di simpan ke database")
    
def main():
    while True:
        print("\n=== Sistem Toko Mainan Jaya ===")
        print("1. Lihat Daftar Barang")
        print("2. Tambah Barang")
        print("3. Keluar aplikasi")
        
        pilihan = input("Pilih menu (1-3): ")
        if pilihan == "1":
            tampilkan_barang()
            input("\nTekan enter untuk kembali ke menu")
        elif pilihan == "2":
            tambah_barang_baru()
            input("\nTekan enter untuk kembali ke menu...")
        elif pilihan == "3":
            print("Terimakasih ")
        else:
            print("pilihan tidak valid")
            
            
            
            
            
if __name__ == "__main__":
    main()