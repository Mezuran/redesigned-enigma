import time

import streamlit as st
import pandas as pd

from enigma.libs import Database

@st.dialog("Tambah Barang Baru")
def show_tambah_barang_form():
    with st.form("form_tambah_barang"):
        nama_barang = st.text_input(":material/box: Nama Barang", placeholder="Cth: Energen")
        harga_satuan = st.number_input(":material/attach_money: Harga Satuan", min_value=0.01)

        try:
            supplier_df = Database.get_data('SELECT nama_supplier FROM supplier')
            supplier_list = supplier_df['nama_supplier'].tolist() if not supplier_df.empty else []
        except:
            supplier_list = []
            
        nama_supplier = st.selectbox('Supplier', supplier_list)

        submitted = st.form_submit_button("Tambah", key='btn-tambah-barang')
        if submitted:
            if not nama_supplier:
                st.error('Supplier tidak boleh kosong')
                return
            
            if len(nama_barang) <= 0:
                st.error('Nama barang tidak boleh kosong')
                return

            try:
                query_get_id = "SELECT id_supplier FROM supplier WHERE nama_supplier = :nama"
                df_id = Database.get_data(query_get_id, {'nama': nama_supplier})
                
                if df_id.empty:
                    st.error("Data supplier tidak ditemukan.")
                    return
                
                id_supplier = df_id.iloc[0]['id_supplier']

                query_insert = "INSERT INTO barang (nama_barang, harga_satuan, id_supplier) VALUES (:nama, :harga, :id_sup)"
                params = {"nama": nama_barang, "harga": harga_satuan, "id_sup": int(id_supplier)}
                
                success, msg = Database.run_query(query_insert, params)
                
                if success:
                    st.toast(f"Berhasil menyimpan: {nama_barang}")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(f"Gagal menyimpan: {msg}")

            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")

@st.dialog('Hapus Barang')
def show_hapus_barang_form():
    with st.form('form_hapus_barang'):
        try:
            barang_df = Database.get_data('SELECT nama_barang FROM barang')
            barang_list = barang_df['nama_barang'].tolist() if not barang_df.empty else []
        except:
            barang_list = []

        list_barang = st.multiselect('Pilih barang yang ingin di hapus', barang_list, placeholder='Pilih barang...')

        submitted = st.form_submit_button("Hapus", key='btn-hapus-barang')
        if submitted:
            if len(list_barang) == 0:
                st.error('Silahkan pilih barang yang ingin di hapus.')
                return
            
            try:
                for item in list_barang:
                    query_delete = "DELETE FROM barang WHERE nama_barang = :nama"
                    Database.run_query(query_delete, {"nama": item})
                
                st.toast(f"Berhasil menghapus {len(list_barang)} barang.")
                time.sleep(1)
                st.rerun()
            except Exception as e:
                st.error(f"Gagal menghapus data: {e}")

@st.dialog("Tambah Supplier Baru")
def show_tambah_supplier_form():
    with st.form("form_tambah_supplier"):
        nama = st.text_input(":material/apartment: Nama Supplier", placeholder="Cth: PT. Sejahtera")
        telp = st.text_input(":material/call: No. Telepon", placeholder="08xxxx")
        alamat = st.text_area(":material/location_on: Alamat", placeholder="Jl. Sudirman No. 1")

        submitted = st.form_submit_button("Tambah", key='btn-tambah-supplier')
        if submitted:
            if not nama:
                st.error('Nama supplier tidak boleh kosong')
                return
            
            query = "INSERT INTO supplier (nama_supplier, no_telp, alamat) VALUES (:nama, :telp, :alamat)"
            params = {"nama": nama, "telp": telp, "alamat": alamat}
            
            success, msg = Database.run_query(query, params)
            
            if success:
                st.toast(f"Berhasil menyimpan: {nama}")
                time.sleep(1)
                st.rerun()
            else:
                st.error(f"Gagal menyimpan: {msg}")

@st.dialog('Hapus Supplier')
def show_hapus_supplier_form():
    with st.form('form_hapus_supplier'):
        try:
            df = Database.get_data('SELECT nama_supplier FROM supplier')
            options = df['nama_supplier'].tolist() if not df.empty else []
        except:
            options = []

        selected_items = st.multiselect('Pilih supplier yang ingin dihapus', options, placeholder='Pilih supplier...')

        submitted = st.form_submit_button("Hapus", key='btn-hapus-supplier')
        if submitted:
            if not selected_items:
                st.error('Silahkan pilih data yang ingin dihapus.')
                return
            
            try:
                for item in selected_items:
                    query = "DELETE FROM supplier WHERE nama_supplier = :nama"
                    Database.run_query(query, {"nama": item})
                
                st.toast(f"Berhasil menghapus {len(selected_items)} data.")
                time.sleep(1)
                st.rerun()
            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")

@st.dialog("Tambah Customer Baru")
def show_tambah_customer_form():
    with st.form("form_tambah_customer"):
        nama = st.text_input(":material/person: Nama Customer", placeholder="Cth: Budi Santoso")
        telp = st.text_input(":material/call: No. Telepon", placeholder="08xxxx")
        alamat = st.text_area(":material/location_on: Alamat", placeholder="Jl. Melati...")

        submitted = st.form_submit_button("Tambah", key='btn-tambah-customer')
        if submitted:
            if not nama:
                st.error('Nama customer tidak boleh kosong')
                return
            
            query = "INSERT INTO customer (nama_customer, no_telp, alamat) VALUES (:nama, :telp, :alamat)"
            params = {"nama": nama, "telp": telp, "alamat": alamat}
            
            success, msg = Database.run_query(query, params)
            
            if success:
                st.toast(f"Berhasil menyimpan: {nama}")
                time.sleep(1)
                st.rerun()
            else:
                st.error(f"Gagal menyimpan: {msg}")

@st.dialog('Hapus Customer')
def show_hapus_customer_form():
    with st.form('form_hapus_customer'):
        try:
            df = Database.get_data('SELECT nama_customer FROM customer')
            options = df['nama_customer'].tolist() if not df.empty else []
        except:
            options = []

        selected_items = st.multiselect('Pilih customer yang ingin dihapus', options, placeholder='Pilih customer...')

        submitted = st.form_submit_button("Hapus", key='btn-hapus-customer')
        if submitted:
            if not selected_items:
                st.error('Silahkan pilih data yang ingin dihapus.')
                return
            
            try:
                for item in selected_items:
                    query = "DELETE FROM customer WHERE nama_customer = :nama"
                    Database.run_query(query, {"nama": item})
                
                st.toast(f"Berhasil menghapus {len(selected_items)} data.")
                time.sleep(1)
                st.rerun()
            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")

@st.dialog("Catat Barang Masuk")
def show_tambah_barang_masuk_form():
    with st.form("form_barang_masuk"):
        try:
            barang_df = Database.get_data('SELECT nama_barang FROM barang')
            list_barang = barang_df['nama_barang'].tolist() if not barang_df.empty else []
        except:
            list_barang = []

        try:
            supplier_df = Database.get_data('SELECT nama_supplier FROM supplier')
            list_supplier = supplier_df['nama_supplier'].tolist() if not supplier_df.empty else []
        except:
            list_supplier = []

        nama_barang = st.selectbox(":material/box: Pilih Barang", list_barang)
        nama_supplier = st.selectbox(":material/apartment: Pilih Supplier", list_supplier)
        jumlah = st.number_input(":material/numbers: Jumlah Masuk", min_value=1, value=1)

        submitted = st.form_submit_button("Simpan Data", key='btn-simpan-masuk')
        
        if submitted:
            if not nama_barang or not nama_supplier:
                st.error("Barang dan Supplier harus dipilih.")
                return

            try:
                df_b = Database.get_data("SELECT id_barang FROM barang WHERE nama_barang = :nama", {'nama': nama_barang})
                if df_b.empty:
                    st.error("ID Barang tidak ditemukan.")
                    return
                id_barang = df_b.iloc[0]['id_barang']

                df_s = Database.get_data("SELECT id_supplier FROM supplier WHERE nama_supplier = :nama", {'nama': nama_supplier})
                if df_s.empty:
                    st.error("ID Supplier tidak ditemukan.")
                    return
                id_supplier = df_s.iloc[0]['id_supplier']

                query_insert = """
                    INSERT INTO barang_masuk (id_barang, id_supplier, jumlah) 
                    VALUES (:id_brg, :id_sup, :qty)
                """
                params = {
                    "id_brg": int(id_barang), 
                    "id_sup": int(id_supplier), 
                    "qty": int(jumlah)
                }
                
                success, msg = Database.run_query(query_insert, params)
                
                if success:
                    st.toast(f"Berhasil mencatat masuk: {nama_barang} ({jumlah} pcs)")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error(f"Gagal menyimpan: {msg}")

            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")

@st.dialog("Buat Transaksi Baru")
def show_tambah_transaksi_form():
    if "trx_cart" not in st.session_state:
        st.session_state["trx_cart"] = []

    st.caption("Data Pelanggan")
    try:
        cust_df = Database.get_data('SELECT nama_customer FROM customer')
        list_cust = cust_df['nama_customer'].tolist() if not cust_df.empty else []
    except:
        list_cust = []

    selected_cust = st.selectbox("Pilih Customer", list_cust, key="trx_cust")

    st.divider()

    st.caption("Input Barang")
    
    try:
        query_barang = "SELECT nama_barang, harga_satuan, sisa_stok FROM view_stok_barang WHERE sisa_stok > 0"
        barang_df = Database.get_data(query_barang)
        
        if not barang_df.empty:
            list_barang = barang_df['nama_barang'].tolist()
            map_harga = dict(zip(barang_df['nama_barang'], barang_df['harga_satuan']))
            map_stok = dict(zip(barang_df['nama_barang'], barang_df['sisa_stok']))
        else:
            list_barang = []
            map_harga = {}
            map_stok = {}
    except:
        list_barang = []

    col_input1, col_input2, col_input3 = st.columns([3, 2, 2], vertical_alignment="top")
    
    with col_input1:
        item_picked = st.selectbox("Pilih Barang", list_barang, key="trx_item", placeholder="Pilih barang...")
    
    with col_input2:
        stok_tersedia = map_stok.get(item_picked, 0)
        qty_picked = st.number_input("Qty", min_value=1, value=1, key="trx_qty")
        st.caption(f"Stok: {stok_tersedia}")

    with col_input3:
        st.subheader('')
        if st.button("Add", icon=":material/add_shopping_cart:", width='stretch'):
            if not item_picked:
                st.error("Pilih barang dulu.")
            else:
                qty_in_cart = sum(item['qty'] for item in st.session_state["trx_cart"] if item['nama_barang'] == item_picked)
                total_request = qty_picked + qty_in_cart
                
                if total_request > stok_tersedia:
                    st.error(f"❌ Stok tidak cukup! Sisa: {stok_tersedia}, Di keranjang: {qty_in_cart}, Minta: {qty_picked}")
                else:
                    harga_satuan = map_harga.get(item_picked, 0)
                    subtotal = harga_satuan * qty_picked
                    
                    st.session_state["trx_cart"].append({
                        "nama_barang": item_picked,
                        "qty": qty_picked,
                        "harga": harga_satuan,
                        "subtotal": subtotal
                    })
                    st.rerun()

    st.divider()
    st.subheader("Keranjang Belanja")

    if len(st.session_state["trx_cart"]) > 0:
        cart_df = pd.DataFrame(st.session_state["trx_cart"])
        st.dataframe(
            cart_df, 
            hide_index=True, 
            width='stretch',
            column_config={
                "nama_barang": "Barang",
                "qty": "Jumlah",
                "harga": st.column_config.NumberColumn("Harga", format="$ %d"),
                "subtotal": st.column_config.NumberColumn("Subtotal", format="$ %d")
            }
        )

        grand_total = sum(item['subtotal'] for item in st.session_state["trx_cart"])
        st.markdown(f"<h3 style='text-align: right'>Total: $ {grand_total:,.0f}</h3>", unsafe_allow_html=True)

        col_act1, col_act2 = st.columns([1, 1])
        with col_act1:
            if st.button("Hapus Keranjang", icon=":material/delete_forever:", width='stretch'):
                st.session_state["trx_cart"] = []
                st.rerun()

        with col_act2:
            if st.button("Proses Transaksi", type="primary", icon=":material/payments:", width='stretch'):
                if not selected_cust:
                    st.error("Pilih customer terlebih dahulu.")
                else:
                    process_checkout(selected_cust)

    else:
        st.info("Keranjang masih kosong.")

def process_checkout(customer_name):
    """Fungsi helper untuk menyimpan semua isi keranjang ke database"""
    try:
        df_c = Database.get_data("SELECT id_customer FROM customer WHERE nama_customer = :nama", {'nama': customer_name})
        id_customer = df_c.iloc[0]['id_customer']

        Database.run_query("INSERT INTO transaksi (id_customer, tanggal) VALUES (:id_cust, NOW())", {"id_cust": int(id_customer)})

        df_last = Database.get_data("SELECT MAX(id_transaksi) as last_id FROM transaksi")
        id_transaksi = df_last.iloc[0]['last_id']

        for item in st.session_state["trx_cart"]:
            df_b = Database.get_data("SELECT id_barang FROM barang WHERE nama_barang = :nama", {'nama': item['nama_barang']})
            id_barang = df_b.iloc[0]['id_barang']

            q_detail = """
                INSERT INTO detail_transaksi (id_transaksi, id_barang, jumlah, harga_deal) 
                VALUES (:id_trx, :id_brg, :qty, :harga)
            """
            p_detail = {
                "id_trx": int(id_transaksi),
                "id_brg": int(id_barang),
                "qty": int(item['qty']),
                "harga": float(item['harga'])
            }
            Database.run_query(q_detail, p_detail)

            q_keluar = """
                INSERT INTO barang_keluar (id_barang, id_customer, jumlah, tanggal) 
                VALUES (:id_brg, :id_cust, :qty, NOW())
            """
            p_keluar = {
                "id_brg": int(id_barang),
                "id_cust": int(id_customer),
                "qty": int(item['qty'])
            }
            Database.run_query(q_keluar, p_keluar)

        st.session_state["trx_cart"] = []
        st.toast("✅ Transaksi Berhasil Disimpan!")
        time.sleep(1.5)
        st.rerun()

    except Exception as e:
        st.error(f"Gagal memproses transaksi: {e}")