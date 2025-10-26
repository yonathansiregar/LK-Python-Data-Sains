students = {}

while True:
    print("Menu: ")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Mahasiswa")
    print("3. Cari Mahasiswa Berdasarkan NIM")
    print("4. Hapus Mahasiswa Berdasarkan NIM")
    print("5. Keluar")
    choice = input("Pilih opsi (1-5): ").strip()
    if choice == '1':
        nim = input("Masukkan NIM: ").strip()
        if nim in students:
            print("Mahasiswa dengan NIM ini sudah ada.")
            continue
        nama = input("Masukkan Nama: ").strip()
        prodi = input("Masukkan Program Studi: ").strip()
        try:
            ipk = float(input("Masukkan IPK: ").strip())
        except ValueError:
            print("IPK harus berupa angka.")
            continue
        students[nim] = {'nama': nama, 'prodi': prodi, 'ipk': ipk}
    elif choice == '2':
        if not students:
            print("Tidak ada mahasiswa.")
        else:
            print("Daftar Mahasiswa:")
            for nim, info in students.items():
                print(f"NIM: {nim}, Nama: {info['nama']}, Prodi: {info['prodi']}, IPK: {info['ipk']}")
    elif choice == '3':
        nim = input("Masukkan NIM yang ingin dicari: ").strip()
        if nim in students:
            info = students[nim]
            print(f"NIM: {nim}, Nama: {info['nama']}, Prodi: {info['prodi']}, IPK: {info['ipk']}")
        else:
            print("Mahasiswa dengan NIM ini tidak ditemukan.")
    elif choice == '4':
        nim = input("Masukkan NIM yang ingin dihapus: ").strip()
        if nim in students: 
            del students[nim]
            print("Mahasiswa berhasil dihapus.")
        else:
            print("Mahasiswa dengan NIM ini tidak ditemukan.")
    elif choice == '5':
        print("Keluar dari program.")
        break
    else:
        print("Pilihan tidak valid. Silakan pilih antara 1-5.")