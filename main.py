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
