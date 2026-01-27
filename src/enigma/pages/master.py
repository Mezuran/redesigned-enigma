import time
import streamlit as st

from enigma.components import Form
from enigma.libs import Database

PAGE_CONFIG = {"title": "Master Data", "icon": ":material/data_table:"}

st.markdown('''
    # Master Data
''')

first_tab, second_tab, third_tab = st.tabs([':material/package: Barang', ':material/person: Customer', ':material/local_shipping: Supplier'])
with first_tab:
    first_col, second_col, third_col = st.columns([1, 1, 1], gap='small', vertical_alignment='center', width='stretch')
    with first_col:
        if st.button('Tambah Barang', icon=':material/add:', width='stretch'):
            Form.show_tambah_barang_form()
    with second_col:
        if st.button('Hapus Barang', icon=':material/remove:', width='stretch'):
            Form.show_hapus_barang_form()

    query_barang = """
        SELECT 
            b.id_barang, 
            b.nama_barang, 
            b.harga_satuan,
            b.id_supplier,
            s.nama_supplier
        FROM barang b
        LEFT JOIN supplier s ON b.id_supplier = s.id_supplier
    """
    df_barang = Database.get_data(query_barang)

    supplier_df = Database.get_data("SELECT id_supplier, nama_supplier FROM supplier")
    supplier_options = supplier_df["nama_supplier"].tolist()

    edited_df = st.data_editor(
        df_barang,
        key='barang_table',
        hide_index=True,
        column_config={
            "id_supplier": None, 
            "id_barang": st.column_config.NumberColumn(
                label="ID",
                disabled=True,
                width="small"
            ),
            "nama_barang": st.column_config.TextColumn(
                label="Nama Barang",
                width="medium",
                required=True
            ),
            "nama_supplier": st.column_config.SelectboxColumn(
                "Supplier",
                options=supplier_options,
                required=True,
                width="medium"
            ),
            "harga_satuan": st.column_config.NumberColumn(
                "Harga Satuan",
                format="$ %.2f",
                required=True,
                min_value=0.01
            )
        }
    )

    changes = st.session_state["barang_table"]["edited_rows"]
    if len(changes) > 0:
        with third_col:
            if st.button(":material/edit: Simpan Perubahan", width='stretch', key='btn_edit_barang'):
                try:
                    changes = st.session_state["barang_table"]["edited_rows"]
                    map_nama_ke_id = dict(zip(supplier_df['nama_supplier'], supplier_df['id_supplier']))

                    for index, row_changes in changes.items():
                        current_id = df_barang.iloc[index]['id_barang']
                        
                        if 'nama_supplier' in row_changes:
                            nama_baru = row_changes.pop('nama_supplier') 
                            id_baru = map_nama_ke_id.get(nama_baru)
                            
                            if id_baru is not None:
                                row_changes['id_supplier'] = id_baru
                            else:
                                st.warning(f"Supplier '{nama_baru}' tidak ditemukan ID-nya.")
                                continue

                        set_clause = ", ".join([f"{col}=:{col}" for col in row_changes.keys()])
                        query = f"UPDATE barang SET {set_clause} WHERE id_barang=:pk" # Sesuaikan 'id_barang'
                        
                        params = row_changes.copy()
                        params['pk'] = current_id
                        
                        Database.run_query(query, params)

                    st.toast("✅ Data Barang berhasil disimpan!")
                    time.sleep(2)
                    st.rerun()
                except Exception as e:
                    st.error(f"Gagal update: {e}")

with second_tab:
    # --- Layout Tombol ---
    c_col1, c_col2, c_col3 = st.columns([1, 1, 1], gap='small', vertical_alignment='center')
    
    with c_col1:
        if st.button('Tambah Customer', icon=':material/add:', width='stretch'):
            Form.show_tambah_customer_form() # Pastikan fungsi ini ada di Form.py
    with c_col2:
        if st.button('Hapus Customer', icon=':material/remove:', width='stretch'):
            Form.show_hapus_customer_form() # Pastikan fungsi ini ada di Form.py

    # --- Ambil Data ---
    df_customer = Database.get_data("SELECT * FROM customer")

    # --- Tampilkan Editor ---
    edited_customer = st.data_editor(
        df_customer,
        key='customer_table', # Key unik untuk session state
        hide_index=True,
        column_config={
            "id_customer": st.column_config.NumberColumn(
                "ID", disabled=True, width="small"
            ),
            "nama_customer": st.column_config.TextColumn(
                "Nama Customer", required=True, width="medium"
            ),
            "no_telp": st.column_config.TextColumn(
                "No. Telepon", width="medium"
            ),
            "alamat": st.column_config.TextColumn(
                "Alamat", width="large"
            )
        }
    )

    # --- Logika Simpan ---
    cust_changes = st.session_state["customer_table"]["edited_rows"]
    if len(cust_changes) > 0:
        with c_col3:
            if st.button(":material/edit: Simpan Perubahan", width='stretch', key='btn_save_cust'):
                try:
                    for index, row_changes in cust_changes.items():
                        # Ambil Primary Key (id_customer)
                        current_id = df_customer.iloc[index]['id_customer']
                        
                        # Susun Query UPDATE Dinamis
                        set_clause = ", ".join([f"{col}=:{col}" for col in row_changes.keys()])
                        query = f"UPDATE customer SET {set_clause} WHERE id_customer=:pk"
                        
                        params = row_changes.copy()
                        params['pk'] = current_id
                        
                        Database.run_query(query, params)

                    st.toast("✅ Data Customer berhasil disimpan!")
                    time.sleep(2) # Delay sedikit agar toast terbaca
                    st.rerun()
                except Exception as e:
                    st.error(f"Gagal update customer: {e}") 

with third_tab:
    # --- Layout Tombol ---
    s_col1, s_col2, s_col3 = st.columns([1, 1, 1], gap='small', vertical_alignment='center')
    
    with s_col1:
        if st.button('Tambah Supplier', icon=':material/add:', width='stretch'):
            Form.show_tambah_supplier_form() 
    with s_col2:
        if st.button('Hapus Supplier', icon=':material/remove:', width='stretch'):
            Form.show_hapus_supplier_form() 

    # --- Ambil Data ---
    df_supplier = Database.get_data("SELECT * FROM supplier")

    # --- Tampilkan Editor ---
    edited_supplier = st.data_editor(
        df_supplier,
        key='supplier_table', # Key harus beda dengan customer/barang
        hide_index=True,
        column_config={
            "id_supplier": st.column_config.NumberColumn(
                "ID", disabled=True, width="small"
            ),
            "nama_supplier": st.column_config.TextColumn(
                "Nama Supplier", required=True, width="medium"
            ),
            "no_telp": st.column_config.TextColumn(
                "No. Telepon", width="medium"
            ),
            "alamat": st.column_config.TextColumn(
                "Alamat", width="large"
            )
        }
    )

    # --- Logika Simpan ---
    sup_changes = st.session_state["supplier_table"]["edited_rows"]
    if len(sup_changes) > 0:
        with s_col3:
            if st.button(":material/edit: Simpan Perubahan", width='stretch', key='btn_save_sup'):
                try:
                    for index, row_changes in sup_changes.items():
                        # Ambil Primary Key (id_supplier)
                        current_id = df_supplier.iloc[index]['id_supplier']
                        
                        # Susun Query UPDATE Dinamis
                        set_clause = ", ".join([f"{col}=:{col}" for col in row_changes.keys()])
                        query = f"UPDATE supplier SET {set_clause} WHERE id_supplier=:pk"
                        
                        params = row_changes.copy()
                        params['pk'] = current_id
                        
                        Database.run_query(query, params)

                    st.toast("✅ Data Supplier berhasil disimpan!")
                    time.sleep(2)
                    st.rerun()
                except Exception as e:
                    st.error(f"Gagal update supplier: {e}")