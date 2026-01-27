import streamlit as st
import pandas as pd

from enigma.libs import Database
from enigma.components import Form

PAGE_CONFIG = {"title": "My Dashboard", "icon": ":material/home:"}

st.markdown('''
    # Dashboard
''')

try:
    df_analytics = Database.get_data('SELECT * FROM view_detail_transaksi')
    
    if not df_analytics.empty:
        df_analytics['tanggal'] = pd.to_datetime(df_analytics['tanggal'])
        df_analytics['tanggal_only'] = df_analytics['tanggal'].dt.date
    
    with st.container():
        m_col1, m_col2, m_col3 = st.columns(3)
        
        if not df_analytics.empty:
            total_omset = df_analytics['subtotal'].sum()
            total_transaksi = df_analytics['id_transaksi'].nunique()
            total_items = df_analytics['jumlah'].sum()
        else:
            total_omset = 0
            total_transaksi = 0
            total_items = 0

        m_col1.metric("Total Omset", f"Rp {total_omset:,.0f}", help="Total pendapatan kotor")
        m_col2.metric("Total Transaksi", f"{total_transaksi} Transaksi", help="Jumlah struk transaksi")
        m_col3.metric("Barang Terjual", f"{total_items} Pcs", help="Total kuantitas barang keluar")

    st.divider()

    if not df_analytics.empty:
        c_chart1, c_chart2 = st.columns([2, 1])

        with c_chart1:
            st.subheader("Tren Penjualan Harian")

            daily_sales = df_analytics.groupby('tanggal_only')['subtotal'].sum().reset_index()
            
            st.line_chart(
                daily_sales,
                x='tanggal_only',
                y='subtotal',
                color='#FF4B4B',
                height=300
            )

        with c_chart2:
            st.subheader("Top 5 Produk")

            top_products = df_analytics.groupby('nama_barang')['jumlah'].sum().reset_index()
            top_products = top_products.sort_values(by='jumlah', ascending=False).head(5)
            
            st.bar_chart(
                top_products,
                x='nama_barang',
                y='jumlah',
                horizontal=True,
                height=300
            )
    else:
        st.info("Belum ada data transaksi untuk ditampilkan di grafik.")

except Exception as e:
    st.error(f"Gagal memuat analytics: {e}")

st.divider()

first_tab, second_tab = st.tabs([':material/package: Transaksi', ':material/box: Stock Barang'])

with first_tab:
    first_col, second_col, third_col = st.columns([1, 1, 1], gap='small', vertical_alignment='center', width='stretch')
    
    with first_col:
        if st.button(':material/input: Catat Transaksi', width='stretch'):
            Form.show_tambah_transaksi_form()

    try:
        df_transaksi = Database.get_data('SELECT * FROM view_detail_transaksi ORDER BY tanggal DESC')
        
        st.data_editor(
            df_transaksi, 
            hide_index=True,
            column_config={
                "id_transaksi": st.column_config.NumberColumn("ID Trx", width="small"),
                "tanggal": st.column_config.DatetimeColumn("Waktu", format="DD MMM, HH:mm"),
                "harga_saat_beli": st.column_config.NumberColumn("Harga Deal", format="$ %d"),
                "subtotal": st.column_config.NumberColumn("Subtotal", format="$ %d"),
            },
            disabled=True
        )
    except Exception as e:
        st.error(f"Gagal memuat data transaksi: {e}")

with second_tab:
    try:
        df_stok = Database.get_data('SELECT * FROM view_stok_barang')
        
        st.data_editor(
            df_stok, 
            hide_index=True,
            column_config={
                "id_barang": st.column_config.NumberColumn("ID", width="small"),
                "total_masuk": st.column_config.NumberColumn("Total Masuk"),
                "total_keluar": st.column_config.NumberColumn("Total Keluar"),
                "sisa_stok": st.column_config.ProgressColumn(
                    "Sisa Stok", 
                    format="%d pcs",
                    min_value=0,
                    max_value=1000,
                ),
            },
            disabled=True
        )
    except Exception as e:
        st.error(f"Gagal memuat stok: {e}")