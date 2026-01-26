import streamlit as st

from enigma.components import Form
from enigma.libs import Database

PAGE_CONFIG = {"title": "Master Data", "icon": ":material/data_table:"}

st.markdown('''
    # Master Data
''')

first_tab, second_tab, third_tab = st.tabs(['Barang', 'Customer', 'Supplier'])
with first_tab:
    _, first_col, second_col, third_col = st.columns([8, 1, 1, 1], gap='small', vertical_alignment='center')
    with first_col:
        if st.button('Tambah Barang', icon=':material/add:', width='stretch'):
            Form.show_tambah_barang_form()
    with second_col:
        if st.button('Edit Barang', icon=':material/edit:', width='stretch'):
            ...
    with third_col:
        if st.button('Hapus Barang', icon=':material/remove:', width='stretch'):
            ...

    df_barang = Database.get_data('SELECT * FROM barang')
    st.dataframe(df_barang)

with second_tab:
    st.write("Fitur Customer belum tersedia")

with third_tab:
    st.write("Fitur Supplier belum tersedia")