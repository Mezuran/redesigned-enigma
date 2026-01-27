import time
import streamlit as st
from enigma.libs import Database

# ===========================
# 📦 BAGIAN BARANG
# ===========================

@st.dialog("Tambah Barang Baru")
def show_tambah_barang_form():
    with st.form("form_tambah_barang"):
        # PERBAIKAN: Pindahkan icon ke dalam string label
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
                    st.success(f"Berhasil menyimpan: {nama_barang}")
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
                
                st.success(f"Berhasil menghapus {len(list_barang)} barang.")
                time.sleep(1)
                st.rerun()
            except Exception as e:
                st.error(f"Gagal menghapus data: {e}")

# ===========================
# 🏭 BAGIAN SUPPLIER
# ===========================

@st.dialog("Tambah Supplier Baru")
def show_tambah_supplier_form():
    with st.form("form_tambah_supplier"):
        # PERBAIKAN: Hapus parameter icon, pindahkan ke label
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
                st.success(f"Berhasil menyimpan: {nama}")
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
                
                st.success(f"Berhasil menghapus {len(selected_items)} data.")
                time.sleep(1)
                st.rerun()
            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")

# ===========================
# 👥 BAGIAN CUSTOMER
# ===========================

@st.dialog("Tambah Customer Baru")
def show_tambah_customer_form():
    with st.form("form_tambah_customer"):
        # PERBAIKAN: Hapus parameter icon, pindahkan ke label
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
                st.success(f"Berhasil menyimpan: {nama}")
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
                
                st.success(f"Berhasil menghapus {len(selected_items)} data.")
                time.sleep(1)
                st.rerun()
            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")