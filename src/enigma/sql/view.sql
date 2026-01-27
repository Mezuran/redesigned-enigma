CREATE OR REPLACE VIEW view_stok_barang AS
SELECT 
    b.id_barang,
    b.nama_barang,
    b.harga_satuan,
    COALESCE((SELECT SUM(jumlah) FROM barang_masuk WHERE id_barang = b.id_barang), 0) AS total_masuk,
    COALESCE((SELECT SUM(jumlah) FROM barang_keluar WHERE id_barang = b.id_barang), 0) AS total_keluar,
    (
        COALESCE((SELECT SUM(jumlah) FROM barang_masuk WHERE id_barang = b.id_barang), 0) - 
        COALESCE((SELECT SUM(jumlah) FROM barang_keluar WHERE id_barang = b.id_barang), 0)
    ) AS sisa_stok
FROM barang b;

CREATE OR REPLACE VIEW view_detail_transaksi AS
SELECT 
    t.id_transaksi,
    t.tanggal,
    c.nama_customer,
    b.nama_barang,
    dt.harga_deal AS harga_saat_beli,
    dt.jumlah,
    (dt.harga_deal * dt.jumlah) AS subtotal
FROM transaksi t
JOIN customer c ON t.id_customer = c.id_customer
JOIN detail_transaksi dt ON t.id_transaksi = dt.id_transaksi
JOIN barang b ON dt.id_barang = b.id_barang;