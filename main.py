"""
Entry point untuk Streamlit Cloud deployment.
File ini harus ada di root agar Streamlit Community Cloud mendeteksinya.
"""

import sys
import os

# Tambahkan root ke path supaya import src.pca_engine berjalan
sys.path.insert(0, os.path.dirname(__file__))

# Import dan jalankan app utama
exec(open(os.path.join(os.path.dirname(__file__), "streamlit_app", "app.py")).read())
