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
            
            
        