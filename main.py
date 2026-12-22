# ==============================================================================
# PROYEK AKHIR STRUKTUR DATA — WARKOP WALIKOTA (KELOMPOK 7)
# Pembagian Modul:
# 1. Zulfikar : Modul 1 (Circular Singly Linked List + count_nodes + cari termahal)
#               & Modul 3A (Stack Manual Undo Item)
# 2. Nazlah   : Modul 2 (Queue Dapur: All-Makanan setelah Minuman selesai)
#               & Modul 3B (Doubly Linked List Riwayat Struk)
# 3. Siti     : Modul 4 (Bubble Sort Menu Nama Z-A + Selection Sort Omzet Desc
#               + Simpan Laporan laporan_warkop_walikota.txt)
# ==============================================================================



# MODUL 1: CIRCULAR SINGLY LINKED LIST KATALOG MENU & STOK
# ==============================================================================
class ZulfikarMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class ZulfikarMenuCircularLL:
    def __init__(self):
        self.head = None

    def zulfikar_tambah_menu(self, kode, nama, kategori, harga, stok):
        node_baru = ZulfikarMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = node_baru
            node_baru.next = self.head
            return
        curr = self.head
        while curr.next != self.head:
            curr = curr.next
        curr.next = node_baru
        node_baru.next = self.head
        
    def zulfikar_cari_menu(self, kode):
        if self.head is None:
            return None
        curr = self.head
        while True:
            if curr.kode == kode:
                return curr
            curr = curr.next
            if curr == self.head:
                break
        return None

    def zulfikar_kurangi_stok(self, kode, jumlah):
        node = self.zulfikar_cari_menu(kode)
        if node is None or node.stok < jumlah:
            return False
        node.stok = node.stok - jumlah
        return True

    def zulfikar_tambah_stok(self, kode, jumlah):
        node = self.zulfikar_cari_menu(kode)
        if node is not None:
            node.stok = node.stok + jumlah
    
    def zulfikar_count_nodes(self):
        # Menghitung jumlah node aktif pada Circular Singly Linked List
        if self.head is None:
            return 0
        jumlah = 0
        curr = self.head
        while True:
            jumlah = jumlah + 1
            curr = curr.next
            if curr == self.head:
                break
        return jumlah

    def zulfikar_cari_termahal(self):
        # Mencari node menu dengan harga satuan tertinggi
        if self.head is None:
            return None
        termahal = self.head
        curr = self.head.next
        while curr != self.head:
            if curr.harga > termahal.harga:
                termahal = curr
            curr = curr.next
        return termahal

    def zulfikar_ke_list(self):
        hasil = []
        if self.head is None:
            return hasil
        curr = self.head
        while True:
            hasil.append(curr)
            curr = curr.next
            if curr == self.head:
                break
        return hasil

    def zulfikar_tampilkan_menu(self):
        if self.head is None:
            print("Katalog menu kosong.")
            return
        print("\n=== KATALOG MENU WARKOP WALIKOTA (CIRCULAR SLL) ===")
        curr = self.head
        while True:
            print(
                "[", curr.kode, "]",
                curr.nama,
                "|", curr.kategori,
                "| Rp", curr.harga,
                "| Stok:", curr.stok
            )
            curr = curr.next
            if curr == self.head:
                break

# ==============================================================================
# ZULFIKAR — MODUL 3A: STACK MANUAL FITUR UNDO ITEM
# ==============================================================================

class ZulfikarUndoNode:
    def __init__(self, kode_menu, nama_menu, kategori, qty, subtotal):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.qty = qty
        self.subtotal = subtotal
        self.next = None


class ZulfikarUndoStack:
    def __init__(self):
        self.top = None

    def zulfikar_push(self, kode_menu, nama_menu, kategori, qty, subtotal):
        node_baru = ZulfikarUndoNode(kode_menu, nama_menu, kategori, qty, subtotal)
        node_baru.next = self.top
        self.top = node_baru

    def zulfikar_pop(self):
        if self.top is None:
            return None
        diambil = self.top
        self.top = self.top.next
        diambil.next = None
        return diambil

    def zulfikar_kosongkan(self):
        self.top = None

    def zulfikar_is_empty(self):
        return self.top is None

    def zulfikar_ke_ringkasan(self):
        # Mengembalikan (teks_ringkasan, total_harga, semua_makanan)
        total = 0
        teks = ""
        semua_makanan = True
        curr = self.top
        while curr is not None:
            if curr.kategori != "Makanan":
                semua_makanan = False
            bagian = curr.nama_menu + " x" + str(curr.qty)
            if teks == "":
                teks = bagian
            else:
                teks = bagian + ", " + teks
            total = total + curr.subtotal
            curr = curr.next
        return teks, total, semua_makanan
            
            

# MODUL 2: QUEUE ANTREAN DAPUR

class NazlahQueueNode:
    def __init__(self, nomor_pesanan, nama_pelanggan, rincian, total_harga, semua_makanan):
        self.nomor_pesanan = nomor_pesanan
        self.nama_pelanggan = nama_pelanggan
        self.rincian = rincian
        self.total_harga = total_harga
        self.semua_makanan = semua_makanan
        self.next = None


class NazlahQueueDapur:
    def __init__(self):
        self.head = None
        self.tail = None
        self.counter_masuk = 0

    def nazlah_enqueue(self, nama_pelanggan, rincian, total_harga, semua_makanan):
        self.counter_masuk = self.counter_masuk + 1
        
        node_baru = NazlahQueueNode(
            self.counter_masuk, nama_pelanggan, rincian, total_harga, semua_makanan
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        elif semua_makanan:
            # Pesanan khusus Makanan selalu masuk paling belakang (tail)
            self.tail.next = node_baru
            self.tail = node_baru
        else:
            # Pesanan yang ada Minuman didahulukan di depan pesanan All-Makanan
            if self.head.semua_makanan:
                node_baru.next = self.head
                self.head = node_baru
            else:
                curr = self.head
                while curr.next is not None and not curr.next.semua_makanan:
                    curr = curr.next
                node_baru.next = curr.next
                curr.next = node_baru
                if node_baru.next is None:
                    self.tail = node_baru

        return node_baru

    def nazlah_dequeue(self):
        if self.head is None:
            return None
        diproses = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        diproses.next = None
        return diproses

    def nazlah_peek(self):
        return self.head

    def nazlah_tampilkan_antrean(self):
        if self.head is None:
            print("Antrean dapur kosong.")
            return
        print("\n=== ANTREAN DAPUR (HEAD -> TAIL) ===")
        curr = self.head
        posisi = 1
        while curr is not None:
            label = "ALL-MAKANAN" if curr.semua_makanan else "ADA MINUMAN"
            print(
                posisi, ". [#", curr.nomor_pesanan, "][", label, "]",
                curr.nama_pelanggan, "|", curr.rincian, "| Rp", curr.total_harga
            )
            curr = curr.next
            posisi = posisi + 1

#MODUL 3B: DOUBLY LINKED LIST RIWAYAT STRUK LUNAS
class NazlahStrukNode:
    def __init__(self, nomor_pesanan, nama_pelanggan, rincian, total_harga):
        self.nomor_pesanan = nomor_pesanan
        self.nama_pelanggan = nama_pelanggan
        self.rincian = rincian
        self.total_harga = total_harga
        self.prev = None
        self.next = None


class NazlahRiwayatDLL:
    def __init__(self):
        self.head = None
        self.tail = None

    def nazlah_tambah_struk(self, nomor_pesanan, nama_pelanggan, rincian, total_harga):
        node_baru = NazlahStrukNode(nomor_pesanan, nama_pelanggan, rincian, total_harga)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru

    def nazlah_navigasi_struk(self):
        if self.head is None:
            print("Belum ada riwayat struk lunas.")
            return
        curr = self.tail
        while True:
            print("\n--- STRUK LUNAS #", curr.nomor_pesanan, "---")
            print("Pelanggan :", curr.nama_pelanggan)
            print("Item      :", curr.rincian)
            print("Total     : Rp", curr.total_harga)
            print("[P] Sebelumnya | [N] Berikutnya | [K] Kembali")
            pilih = input("Pilih navigasi: ").strip().upper()
            if pilih == "P":
                if curr.prev is not None:
                    curr = curr.prev
                else:
                    print("Sudah berada di struk paling awal.")
            elif pilih == "N":
                if curr.next is not None:
                    curr = curr.next
                else:
                    print("Sudah berada di struk paling baru.")
            elif pilih == "K":
                break
            else:
                print("Pilihan tidak valid.")

    def nazlah_ke_list(self):
        hasil = []
        curr = self.head
        while curr is not None:
            hasil.append(curr)
            curr = curr.next
        return hasil



        #MODUL 4: BUBBLE SORT (NAMA Z-A) + SELECTION SORT (OMZET DESC) & FILE I/O
# ==============================================================================
class SitiAnalitikLaporan:
    def siti_bubble_sort_menu(self, data):
        # Mengurutkan daftar menu berdasarkan NAMA Z-A (Descending)
        n = len(data)
        i = 0
        while i < n - 1:
            j = 0
            while j < n - i - 1:
                if data[j].nama.lower() < data[j + 1].nama.lower():
                    temp = data[j]
                    data[j] = data[j + 1]
                    data[j + 1] = temp
                j = j + 1
            i = i + 1

    def siti_selection_sort_omzet(self, data):
        # Mengurutkan struk lunas berdasarkan OMZET TERBESAR (Descending)
        n = len(data)
        i = 0
        while i < n - 1:
            max_idx = i
            j = i + 1
            while j < n:
                if data[j].total_harga > data[max_idx].total_harga:
                    max_idx = j
                j = j + 1
            if max_idx != i:
                temp = data[i]
                data[i] = data[max_idx]
                data[max_idx] = temp
            i = i + 1

    def siti_simpan_laporan(self, daftar_struk):
        if len(daftar_struk) > 1:
            self.siti_selection_sort_omzet(daftar_struk)

        total_omzet = 0
        f = open("laporan_warkop_walikota.txt", "w")
        f.write("=== LAPORAN TUTUP KASIR WARKOP WALIKOTA (KELOMPOK 7) ===\n")
        f.write("Diurutkan berdasarkan Omzet Terbesar (Selection Sort Manual)\n\n")
        if len(daftar_struk) == 0:
            f.write("Tidak ada transaksi lunas hari ini.\n")
        else:
            idx = 0
            while idx < len(daftar_struk):
                s = daftar_struk[idx]
                total_omzet = total_omzet + s.total_harga
                baris = (
                    str(idx + 1) + ". Struk #" + str(s.nomor_pesanan)
                    + " | " + s.nama_pelanggan
                    + " | " + s.rincian
                    + " | Rp " + str(s.total_harga) + "\n"
                )
                f.write(baris)
                idx = idx + 1

        f.write("\nTOTAL OMZET HARIAN: Rp " + str(total_omzet) + "\n")
        f.close()
        return total_omzet
# ==============================================================================
# PROGRAM UTAMA CLI
# ==============================================================================
def jalankan_program():
    katalog = ZulfikarMenuCircularLL()
    katalog.zulfikar_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    katalog.zulfikar_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    katalog.zulfikar_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    katalog.zulfikar_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)

    keranjang_undo = ZulfikarUndoStack()
    antrean_dapur = NazlahQueueDapur()
    riwayat_struk = NazlahRiwayatDLL()
    analitik = SitiAnalitikLaporan()

    while True:
        print("\n===========================================")
        print("   WARKOP WALIKOTA — KASIR & DAPUR (K7)    ")
        print("===========================================")
        print("1. Tampilkan Katalog Menu")
        print("2. Hitung Node Aktif & Cari Menu Termahal")
        print("3. Urutkan Menu by Nama Z-A (Bubble Sort)")
        print("4. Buat Pesanan & Fitur Undo Item")
        print("5. Lihat Antrean Dapur")
        print("6. Proses Antrean Dapur Terdepan (Dequeue)")
        print("7. Navigasi Riwayat Struk Lunas (DLL)")
        print("8. TUTUP KASIR (Selection Sort -> Laporan .txt)")
        print("0. Keluar")

        menu_pilih = input("Pilih menu: ").strip()

        if menu_pilih == "1":
            katalog.zulfikar_tampilkan_menu()

        elif menu_pilih == "2":
            jumlah = katalog.zulfikar_count_nodes()
            termahal = katalog.zulfikar_cari_termahal()
            print("Jumlah node menu aktif:", jumlah)
            if termahal is not None:
                print(
                    "Menu termahal: [", termahal.kode, "]",
                    termahal.nama, "- Rp", termahal.harga
                )

        elif menu_pilih == "3":
            list_menu = katalog.zulfikar_ke_list()
            if len(list_menu) > 1:
                analitik.siti_bubble_sort_menu(list_menu)
            print("\n=== MENU TERURUT NAMA Z-A (BUBBLE SORT) ===")
            idx = 0
            while idx < len(list_menu):
                m = list_menu[idx]
                print("[", m.kode, "]", m.nama, "| Rp", m.harga, "| Stok:", m.stok)
                idx = idx + 1

        elif menu_pilih == "4":
            nama_pel = input("Nama pelanggan: ").strip()
            if nama_pel == "":
                nama_pel = "Pelanggan"
            keranjang_undo.zulfikar_kosongkan()

            while True:
                katalog.zulfikar_tampilkan_menu()
                print("\n[Kode Menu] Tambah Item | [U] Undo Terakhir | [S] Kirim ke Dapur | [B] Batal")
                aksi = input("Input: ").strip().upper()

                if aksi == "U":
                    batal = keranjang_undo.zulfikar_pop()
                    if batal is None:
                        print("Tidak ada item untuk di-undo.")
                    else:
                        katalog.zulfikar_tambah_stok(batal.kode_menu, batal.qty)
                        print("Undo berhasil:", batal.nama_menu, "x", batal.qty)

                elif aksi == "S":
                    if keranjang_undo.zulfikar_is_empty():
                        print("Pesanan masih kosong.")
                    else:
                        rincian, total, semua_makanan = keranjang_undo.zulfikar_ke_ringkasan()
                        node_q = antrean_dapur.nazlah_enqueue(
                            nama_pel, rincian, total, semua_makanan
                        )
                        status = "ALL-MAKANAN (Belakang)" if node_q.semua_makanan else "ADA MINUMAN (Didahulukan)"
                        print("Pesanan #", node_q.nomor_pesanan, "masuk antrean sebagai", status)
                        keranjang_undo.zulfikar_kosongkan()
                        break

                elif aksi == "B":
                    while not keranjang_undo.zulfikar_is_empty():
                        batal = keranjang_undo.zulfikar_pop()
                        katalog.zulfikar_tambah_stok(batal.kode_menu, batal.qty)
                    print("Pesanan dibatalkan.")
                    break

                else:
                    if aksi.isdigit():
                        kode_in = int(aksi)
                        item = katalog.zulfikar_cari_menu(kode_in)
                        if item is None:
                            print("Kode menu tidak ditemukan.")
                        else:
                            qty_str = input("Jumlah porsi: ").strip()
                            if qty_str.isdigit() and int(qty_str) > 0:
                                qty = int(qty_str)
                                if katalog.zulfikar_kurangi_stok(kode_in, qty):
                                    sub = item.harga * qty
                                    keranjang_undo.zulfikar_push(
                                        item.kode, item.nama, item.kategori, qty, sub
                                    )
                                    print("Ditambahkan:", item.nama, "x", qty)
                                else:
                                    print("Stok tidak mencukupi.")
                            else:
                                print("Jumlah harus angka > 0.")
                    else:
                        print("Input tidak valid.")

        elif menu_pilih == "5":
            antrean_dapur.nazlah_tampilkan_antrean()

        elif menu_pilih == "6":
            selesai = antrean_dapur.nazlah_dequeue()
            if selesai is None:
                print("Tidak ada antrean yang bisa diproses.")
            else:
                riwayat_struk.nazlah_tambah_struk(
                    selesai.nomor_pesanan,
                    selesai.nama_pelanggan,
                    selesai.rincian,
                    selesai.total_harga
                )
                print("Pesanan #", selesai.nomor_pesanan, "selesai & masuk riwayat struk lunas!")

        elif menu_pilih == "7":
            riwayat_struk.nazlah_navigasi_struk()

        elif menu_pilih == "8":
            daftar_struk = riwayat_struk.nazlah_ke_list()
            total = analitik.siti_simpan_laporan(daftar_struk)
            print("Laporan disimpan ke laporan_warkop_walikota.txt")
            print("Total Omzet Harian: Rp", total)

        elif menu_pilih == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    jalankan_program()