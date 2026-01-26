import time
import streamlit as st

from enigma.libs import Database

@st.dialog("Tambah Barang Baru")
def show_tambah_barang_form():
    with st.form("form_tambah_barang"):
        nama_barang = st.text_input("Nama Barang", placeholder="Cth: Energen", icon=':material/box:')
        st.number_input("Harga Satuan", min_value=0.01, icon=':material/attach_money:')

        try:
            supplier_df = Database.get_data('SELECT nama_supplier FROM supplier')
            if not supplier_df.empty:
                supplier = supplier_df['nama_supplier'].tolist()
            else:
                supplier = []
        except:
            supplier = []
            
        nama_supplier = st.selectbox('Supplier', supplier)

        submitted = st.form_submit_button("Tambah")
        if submitted:
            if not nama_supplier:
                st.error('Supplier tidak boleh kosong (Pastikan data supplier sudah ada)')
                return
            
            if len(nama_barang) <= 0:
                st.error('Nama barang tidak boleh kosong')
                return
            
            st.success(f"Berhasil menyimpan: {nama_barang}")
            time.sleep(1)
            st.rerun()