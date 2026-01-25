import os
import time

import streamlit as st
import pandas as pd

from sqlalchemy.orm.session import Session
from sqlalchemy import text
from typing import Text

current_dir = os.getcwd()
cert_path = os.path.join(current_dir, ".streamlit", "cert.pem")

if not os.path.exists(cert_path):
    st.error(f"File sertifikat tidak ditemukan di: {cert_path}")
    st.stop()

connect_args = {
    "ssl": { "ca": cert_path }
}

conn = st.connection(
    "mysql",
    type="sql",
    connect_args=connect_args
)

def execute_sql_file(filename: Text, session: Session, delimiter=';'):
    with open(filename, 'r') as f:
        content = f.read()

    clean_content = []
    lines = content.split('\n')
    for line in lines:
        if not line.strip().upper().startswith('DELIMITER'):
            clean_content.append(line)
    
    full_sql = '\n'.join(clean_content)
    commands = full_sql.split(delimiter)

    for command in commands:
        final_command = command.strip()
        
        if final_command:
            try:
                session.execute(text(final_command))
                print(f"Berhasil: {final_command[:50]}...")
            except Exception as e:
                print(f"Gagal: {e}")
                
    session.commit()

@st.cache_resource
def init_db():
    with conn.session as s:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        for filename in ['init', 'view']:
            file_path = os.path.join(base_dir, 'sql', f'{filename}.sql')
            execute_sql_file(file_path, s, delimiter=';')

def run_query(query_text, params: dict = None) -> list[bool, Text]:
    try:
        with conn.session as s:
            s.execute(text(query_text), params if params else {})
            s.commit()
        return True, "Berhasil"
    except Exception as e:
        return False, str(e)

@st.cache_resource
def get_data(query_text: Text, params: dict = None) -> pd.DataFrame:
    try:
        with conn.session as s:
            df = conn.query(query_text, params=params, ttl=0)
            return df
    except Exception as e:
        st.error(f"Gagal mengambil data: {e}")
        return pd.DataFrame()

st.set_page_config(layout='wide')

# Inisialisasi Data
init_db()

@st.dialog("Tambah Barang Baru")
def show_tambah_barang_form():
    with st.form("form_tambah_barang"):
        nama_barang = st.text_input("Nama Barang", placeholder="Cth: Energen", icon=':material/box:')
        st.number_input("Harga Satuan", min_value=0.01, icon=':material/attach_money:')

        supplier = get_data('SELECT nama_supplier FROM supplier')
        nama_supplier = st.selectbox('Supplier', supplier)

        submitted = st.form_submit_button("Tambah")
        if submitted:
            if nama_supplier is None:
                st.error('Supplier tidak boleh kosong')
                return
            
            if len(nama_barang) <= 0:
                st.error('Nama barang tidak boleh kosong')
                return
            
            st.success(f"Berhasil menyimpan: {nama_barang}")
            time.sleep(1)
            st.rerun()

def dashboard_page():
    st.markdown('''
        # Dashboard Warung Madura
    ''')

def database_page():
    st.markdown('''
        # Database Manipulation
    ''')

    first_tab, second_tab, third_tab = st.tabs(['Barang', 'Customer', 'Supplier'])
    with first_tab:
        _, first_col, second_col, third_col = st.columns([8.2, 1, 1, 1], gap='small', vertical_alignment='center')
        with first_col:
            if st.button('Tambah Barang', icon=':material/add:', width='stretch'):
                show_tambah_barang_form()
        with second_col:
            edit_barang = st.button('Edit Barang', icon=':material/edit:', width='stretch')
        with third_col:
            hapus_barang = st.button('Hapus Barang', icon=':material/remove:', width='stretch')

        st.dataframe(get_data('SELECT * FROM barang'))

    with second_tab:
        ...

    with third_tab:
        ...

pages = {
    "Pages": [
        st.Page(dashboard_page, title="Dashboard Page", icon=":material/home:"),
        st.Page(database_page, title="Database Manipulation Page", icon=":material/database:")
    ]
}

pg = st.navigation(pages, position="top")
pg.run()