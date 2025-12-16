from database import load_data, save_data

print("+++ tambah barang +++")
def input_angka(koma):
    return int("".join(filter(str.isdigit,input(koma))))

gudang_saat_ini = load_data()
nama = input("masukan nama barang: ")
stok =input_angka("masukan jumlah stok awaL: ")
harga =input_angka("masukan harga barang: ")

barang_baru = {
        "nama": nama,
        "stok": stok,
        "harga": harga
}

gudang_saat_ini.append(barang_baru)

save_data(gudang_saat_ini)
print("Data berhasil di simpan")
