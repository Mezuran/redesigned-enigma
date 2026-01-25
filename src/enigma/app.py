import os
import time
import tempfile
import streamlit as st
import pandas as pd
from sqlalchemy.orm.session import Session
from sqlalchemy import text
from typing import Text

st.set_page_config(layout='wide')

@st.cache_resource
def get_ssl_cert_path():
    if "tidb" in st.secrets and "ssl_cert" in st.secrets["tidb"]:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pem", mode="w") as temp_cert:
            temp_cert.write(st.secrets["tidb"]["ssl_cert"])
            return temp_cert.name
    return None

try:
    ca_cert_path = get_ssl_cert_path()
    
    if not ca_cert_path:
        st.error("Sertifikat SSL tidak ditemukan di secrets.toml!")
        st.stop()

    db_config = st.secrets["tidb"]
    
    conn_str = (
        f"mysql+pymysql://{db_config['user']}:{db_config['password']}@"
        f"{db_config['host']}:{db_config['port']}/{db_config['database']}"
    )

    conn = st.connection(
        "tidb_db",
        type="sql",
        url=conn_str,
        connect_args={
            "ssl": {
                "ca": ca_cert_path,
                "check_hostname": False
            }
        }
    )
except Exception as e:
    st.error(f"Terjadi kesalahan konfigurasi database: {e}")

def execute_sql_file(filename: Text, session: Session, delimiter=';'):
    if not os.path.exists(filename):
        st.warning(f"File SQL tidak ditemukan: {filename}")
        return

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
            except Exception as e:
                print(f"Gagal eksekusi query: {final_command[:30]}... Error: {e}")
                
    session.commit()

@st.cache_resource
def init_db():
    try:
        with conn.session as s:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            path_local = os.path.join(current_dir, 'sql')
            path_root = os.path.abspath(os.path.join(current_dir, "..", "..", "sql"))

            if os.path.exists(path_local):
                sql_dir = path_local
            elif os.path.exists(path_root):
                sql_dir = path_root
            else:
                st.error(f"CRITICAL: Folder 'sql' tidak ditemukan di {path_local} maupun {path_root}")
                return
            
            for filename in ['init', 'view']:
                file_path = os.path.join(sql_dir, f'{filename}.sql')
                execute_sql_file(file_path, s, delimiter=';')
    except Exception as e:
        st.error(f"Gagal inisialisasi DB: {e}")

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
        df = conn.query(query_text, params=params, ttl=0)
        return df
    except Exception as e:
        st.error(f"Gagal mengambil data: {e}")
        return pd.DataFrame()

init_db()

@st.dialog("Tambah Barang Baru")
def show_tambah_barang_form():
    with st.form("form_tambah_barang"):
        nama_barang = st.text_input("Nama Barang", placeholder="Cth: Energen", icon=':material/box:')
        st.number_input("Harga Satuan", min_value=0.01, icon=':material/attach_money:')

        try:
            supplier_df = get_data('SELECT nama_supplier FROM supplier')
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

        df_barang = get_data('SELECT * FROM barang')
        st.dataframe(df_barang)

    with second_tab:
        st.write("Fitur Customer belum tersedia")

    with third_tab:
        st.write("Fitur Supplier belum tersedia")

pages = {
    "Pages": [
        st.Page(dashboard_page, title="Dashboard Page", icon=":material/home:"),
        st.Page(database_page, title="Database Manipulation Page", icon=":material/database:")
    ]
}

pg = st.navigation(pages, position="top")
pg.run()