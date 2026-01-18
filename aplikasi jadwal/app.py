import streamlit as st

# 1. Konfigurasi Halaman & Tema Pro
st.set_page_config(page_title="Digital Schedule by Rafly", page_icon="📅", layout="centered")

# 2. CSS Custom
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;700;800;900&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #1e3a8a 0%, #0f172a 100%);
        color: white;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .main-header {
        text-align: center;
        padding: 30px;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 24px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 25px;
    }

    .schedule-card {
        background: rgba(255, 255, 255, 0.07);
        padding: 20px;
        border-radius: 16px;
        border-left: 6px solid #38bdf8;
        margin-bottom: 15px;
        transition: transform 0.2s;
    }

    .time-badge {
        background: #38bdf8;
        color: #0f172a;
        padding: 6px 14px;
        border-radius: 8px;
        font-size: 1em;
        font-weight: 800;
        display: inline-block;
        margin-bottom: 10px;
    }

    .subject-title {
        font-size: 1.6em; 
        font-weight: 900;
        color: #f8fafc;
        margin: 5px 0;
    }

    .teacher-name {
        color: #e2e8f0; 
        font-size: 1.05em;
        font-weight: 700;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .stSelectbox label p { color: #38bdf8 !important; font-weight: bold; font-size: 1.1em; }
    
    /* MODIFIKASI TOMBOL: TEKS LEBIH TEBAL & BESAR */
    div.stButton {
        text-align: center;
        margin-top: 60px;
    }
    
    div.stButton > button {
        background: #38bdf8;
        color: #0f172a !important;
        border-radius: 12px;
        font-size: 1.2em !important; /* Ukuran teks tombol lebih besar */
        font-weight: 900 !important;  /* Teks tombol sangat tebal */
        width: 280px;                /* Sedikit lebih lebar agar muat teks besar */
        height: 3.8em;
        border: none;
        transition: 0.3s;
        text-transform: uppercase;    /* Membuat teks jadi kapital semua agar makin tegas */
        letter-spacing: 1px;         /* Memberi jarak antar huruf agar mewah */
    }
    
    div.stButton > button:hover {
        background: #7dd3fc;
        box-shadow: 0 0 25px rgba(56, 189, 248, 0.5);
        transform: translateY(-2px);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Header
st.markdown("""
    <div class="main-header">
        <h1 style='margin:0; font-weight:900; letter-spacing:2px;'>DIGITAL SCHEDULE📱</h1>
        <p style='color:#38bdf8; margin:5px 0 0 0; font-weight:600;'>SMAN 3 JOMBANG • Kelas XII</p>
    </div>
    """, unsafe_allow_html=True)

# 4. Data Kelas
opsi_kelas = [f"12-{i}" for i in range(1, 11)]
data_jadwal = {
    "12-1": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.00", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd.Gr."},
            {"Waktu": "09.00 - 10.40", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."},
            {"Waktu": "13.00 - 15.00", "Mapel": "Biologi", "Guru": "Eka Erna Harnani, S.Pd"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Sosiologi", "Guru": "Aini Lutfi, S.Sos"},
            {"Waktu": "08.20 - 09.40", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd."},
            {"Waktu": "10.00 - 11.20", "Mapel": "PKn", "Guru": "Ernie, S.Pd"},
            {"Waktu": "11.20 - 13.40", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"},
            {"Waktu": "13.40 - 15.00", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 09.00", "Mapel": "PAI", "Guru": "Muthiah, S.Ag, M.Pd"},
            {"Waktu": "09.00 - 10.40", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."},
            {"Waktu": "10.40 - 13.40", "Mapel": "Sosiologi", "Guru": "Aini Lutfi, S.Sos"},
            {"Waktu": "13.40 - 15.00", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 08.20", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"},
            {"Waktu": "08.20 - 10.40", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd., Gr."},
            {"Waktu": "10.40 - 12.00", "Mapel": "Biologi", "Guru": "Eka Erna Harmani, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Bahasa Inggris", "Guru": "Ema Sulistiyowati, S.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.45", "Mapel": "PJOK", "Guru": "Joko Widodo, S.Pd"},
            {"Waktu": "08.45 - 09.20", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."},
            {"Waktu": "09.40 - 10.50", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "10.50 - 11.26", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"}
        ]
    },
    "12-2": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.00", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd "},
            {"Waktu": "09.00 - 09.40", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd.Gr. "},
            {"Waktu": "10.00 - 12.00", "Mapel": "Biologi", "Guru": "Eka Erna Harnani, S.Pd "},
            {"Waktu": "13.00 - 15.00", "Mapel": "Sosiologi", "Guru": "Aini Lutfi, S.Sos "}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd.Gr. "},
            {"Waktu": "08.20 - 09.40", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom "},
            {"Waktu": "10.00 - 11.20", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd. "},
            {"Waktu": "11.20 - 13.40", "Mapel": "Biologi", "Guru": "Eka Erna Harnani, S.Pd "},
            {"Waktu": "13.40 - 15.00", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd "}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 09.00", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom "},
            {"Waktu": "09.00 - 10.40", "Mapel": "PAI", "Guru": "Muthiah, S.Ag, M.Pd "},
            {"Waktu": "10.40 - 13.40", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani "},
            {"Waktu": "13.40 - 15.00", "Mapel": "Sosiologi", "Guru": "Aini Lutfi, S.Sos "}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd "},
            {"Waktu": "08.20 - 09.40", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani "},
            {"Waktu": "10.00 - 11.20", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni "},
            {"Waktu": "11.20 - 13.40", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah "},
            {"Waktu": "13.40 - 15.00", "Mapel": "PKn", "Guru": "Ernie, S.Pd "}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd.Gr. "},
            {"Waktu": "08.10 - 10.15", "Mapel": "PJOK", "Guru": "Joko Widodo, S.Pd "},
            {"Waktu": "10.15 - 11.26", "Mapel": "Bahasa Inggris", "Guru": "Ema Sulistiyowati, S.Pd "}
        ]
    },
    "12-3": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.00", "Mapel": "Sosiologi", "Guru": "Aini Lutfi, S.Sos"},
            {"Waktu": "09.00 - 10.40", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd.Gr."},
            {"Waktu": "13.00 - 15.00", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 09.00", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd"},
            {"Waktu": "09.00 - 11.20", "Mapel": "Biologi", "Guru": "Eka Erna Harnani, S.Pd"},
            {"Waktu": "11.20 - 13.40", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"},
            {"Waktu": "13.40 - 15.00", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd.Gr."}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd"},
            {"Waktu": "08.20 - 09.40", "Mapel": "PKn", "Guru": "Ernie, S.Pd."},
            {"Waktu": "10.00 - 11.20", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"},
            {"Waktu": "11.20 - 13.40", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"},
            {"Waktu": "13.40 - 15.00", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd"},
            {"Waktu": "08.20 - 09.40", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "10.00 - 12.00", "Mapel": "Bahasa Inggris", "Guru": "Eka Purnama, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "PAI", "Guru": "Muthiah, S.Ag, M.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom"},
            {"Waktu": "08.10 - 09.20", "Mapel": "Biologi", "Guru": "Eka Erna Harmani, S.Pd"},
            {"Waktu": "09.40 - 10.15", "Mapel": "Bahasa Inggris", "Guru": "Reny Yuanita Sari, S.Pd., Gr."},
            {"Waktu": "10.15 - 11.26", "Mapel": "Sosiologi", "Guru": "Aini Lutfi, S.Sos"}
        ]
    },
    "12-4": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.00", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"},
            {"Waktu": "09.00 - 09.40", "Mapel": "Bahasa Inggris", "Guru": "Eka Purnama, S.Pd"},
            {"Waktu": "10.00 - 12.00", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Bahasa Inggris", "Guru": "Lilis Umijati Surjaningsih"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"},
            {"Waktu": "08.20 - 10.40", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd"},
            {"Waktu": "10.40 - 13.00", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."},
            {"Waktu": "13.40 - 15.00", "Mapel": "Biologi", "Guru": "Eka Erna Harnani, S.Pd"}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 08.20", "Mapel": "PKn", "Guru": "Ernie, S.Pd."},
            {"Waktu": "08.20 - 09.40", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"},
            {"Waktu": "10.00 - 11.20", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"},
            {"Waktu": "11.20 - 13.40", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"},
            {"Waktu": "13.40 - 15.00", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 09.00", "Mapel": "Biologi", "Guru": "Eka Erna Harmani, S.Pd"},
            {"Waktu": "09.00 - 11.20", "Mapel": "PAI", "Guru": "Muthiah, S.Ag, M.Pd"},
            {"Waktu": "11.20 - 13.40", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "13.40 - 15.00", "Mapel": "Bahasa Inggris", "Guru": "Eka Purnama, S.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"},
            {"Waktu": "08.10 - 09.20", "Mapel": "Bahasa Inggris", "Guru": "Lilis Umijati Surjaningsih"},
            {"Waktu": "09.40 - 10.50", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"},
            {"Waktu": "10.50 - 11.26", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."}
        ]
    },
    "12-5": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.00", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"},
            {"Waktu": "09.00 - 09.40", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."},
            {"Waktu": "10.00 - 11.20", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"},
            {"Waktu": "11.20 - 13.40", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"},
            {"Waktu": "13.40 - 15.00", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."},
            {"Waktu": "08.20 - 09.40", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"},
            {"Waktu": "10.00 - 12.00", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Bahasa Inggris", "Guru": "Eka Purnama, S.Pd"}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 09.00", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd"},
            {"Waktu": "09.00 - 10.40", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "10.40 - 11.20", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si."},
            {"Waktu": "11.20 - 13.40", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom"},
            {"Waktu": "13.40 - 15.00", "Mapel": "Bahasa Jepang", "Guru": "Yulia Anggraeni, S.Pd"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"},
            {"Waktu": "08.20 - 09.40", "Mapel": "PKn", "Guru": "Ernie, S.Pd"},
            {"Waktu": "10.00 - 12.00", "Mapel": "Bahasa Jepang", "Guru": "Yulia Anggraeni, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Biologi", "Guru": "Eka Erna Harnani, S.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.45", "Mapel": "PAI", "Guru": "Muthiah, S.Ag, M.Pd"},
            {"Waktu": "08.45 - 09.20", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani"},
            {"Waktu": "09.40 - 11.26", "Mapel": "Biologi", "Guru": "Eka Erna Harnani, S.Pd"}
        ]
    },
    "12-6": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.00", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si. "},
            {"Waktu": "09.00 - 09.40", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom "},
            {"Waktu": "10.00 - 12.00", "Mapel": "Bahasa Inggris", "Guru": "Eka Purnama, S.Pd "},
            {"Waktu": "13.00 - 13.40", "Mapel": "Biologi", "Guru": "Dra. Wenny Wardhani "},
            {"Waktu": "13.40 - 15.00", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah "}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Informatika", "Guru": "Taqwin Muzakki, S.Kom "},
            {"Waktu": "08.20 - 09.40", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si. "},
            {"Waktu": "10.00 - 11.20", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd "},
            {"Waktu": "11.20 - 13.40", "Mapel": "PKn", "Guru": "Ernie, S.Pd "},
            {"Waktu": "13.40 - 15.00", "Mapel": "Biologi", "Guru": "Dra. Wenny Wardhani "}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd "},
            {"Waktu": "08.20 - 10.40", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd "},
            {"Waktu": "10.40 - 12.00", "Mapel": "PAI", "Guru": "Khoirul Anam, S.Ag "},
            {"Waktu": "13.00 - 14.20", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni "},
            {"Waktu": "14.20 - 15.00", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd "}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Biologi", "Guru": "Dra. Wenny Wardhani "},
            {"Waktu": "08.20 - 09.00", "Mapel": "Kimia", "Guru": "Muhammad Idris, S.Si. "},
            {"Waktu": "09.00 - 10.40", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd "},
            {"Waktu": "10.40 - 12.00", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani "},
            {"Waktu": "13.00 - 14.20", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd "},
            {"Waktu": "14.20 - 15.00", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni "}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd "},
            {"Waktu": "08.10 - 09.20", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd "},
            {"Waktu": "09.40 - 11.26", "Mapel": "B. Indonesia", "Guru": "Dra. Tuty Wulandani "}
        ]
    },
    "12-7": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.40", "Mapel": "Bahasa Jepang", "Guru": "Yulia Anggraeni, S.Pd"},
            {"Waktu": "10.00 - 11.20", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "11.20 - 12.00", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Informatika", "Guru": "Siti Maryam, S.Kom"},
            {"Waktu": "08.20 - 10.40", "Mapel": "Biologi", "Guru": "Dra. Wenny Wardhani"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Bahasa Inggris", "Guru": "Ema Sulistiyowati, S.Pd"},
            {"Waktu": "13.00 - 14.20", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"},
            {"Waktu": "14.20 - 15.00", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd"},
            {"Waktu": "08.20 - 10.40", "Mapel": "Biologi", "Guru": "Dra. Wenny Wardhani"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "13.00 - 14.20", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "14.20 - 15.00", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd"},
            {"Waktu": "07.40 - 08.20", "Mapel": "Informatika", "Guru": "Siti Maryam, S.Kom"},
            {"Waktu": "08.20 - 10.40", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd"},
            {"Waktu": "10.40 - 12.00", "Mapel": "PAI", "Guru": "Khoirul Anam, S.Ag"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "Bahasa Inggris", "Guru": "Ema Sulistiyowati, S.Pd"},
            {"Waktu": "08.10 - 09.20", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"},
            {"Waktu": "09.40 - 10.50", "Mapel": "PKn", "Guru": "Ernie, S.Pd"},
            {"Waktu": "10.50 - 11.26", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"}
        ]
    },
    "12-8": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.40", "Mapel": "Geografi", "Guru": "Juli Murtini, S.Pd"},
            {"Waktu": "10.00 - 11.20", "Mapel": "Bahasa Jepang", "Guru": "Yulia Anggraeni, S.Pd"},
            {"Waktu": "11.20 - 12.00", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"},
            {"Waktu": "08.20 - 10.40", "Mapel": "Informatika", "Guru": "Siti Maryam, S.Kom"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "13.00 - 15.00", "Mapel": "PAI", "Guru": "Khoirul Anam, S.Ag"}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Bahasa Inggris", "Guru": "Ema Sulistiyowati, S.Pd"},
            {"Waktu": "08.20 - 10.40", "Mapel": "Geografi", "Guru": "Juli Murtini, S.Pd"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd"},
            {"Waktu": "13.00 - 14.20", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "14.20 - 15.00", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 09.00", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd"},
            {"Waktu": "09.00 - 10.40", "Mapel": "Bahasa Inggris", "Guru": "Eka Purnama, S.Pd"},
            {"Waktu": "10.40 - 12.00", "Mapel": "PKn", "Guru": "Ernie, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Geografi", "Guru": "Juli Murtini, S.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "08.10 - 09.20", "Mapel": "Fisika", "Guru": "Masrukah, S.Pd"},
            {"Waktu": "09.40 - 10.50", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"},
            {"Waktu": "10.50 - 11.26", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"}
        ]
    },
    "12-9": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.00", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "09.00 - 09.40", "Mapel": "Ekonomi", "Guru": "Riska Fimiyana, S.E, M.Pd"},
            {"Waktu": "10.00 - 11.20", "Mapel": "Fisika", "Guru": "Idham Khalid, S.Pd"},
            {"Waktu": "11.20 - 12.00", "Mapel": "Bahasa Inggris", "Guru": "Lilis Umijati Surjaningsih"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "08.20 - 09.40", "Mapel": "PAI", "Guru": "Khoirul Anam, S.Ag"},
            {"Waktu": "10.00 - 12.00", "Mapel": "Bahasa Jepang", "Guru": "Yulia Anggraeni, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Informatika", "Guru": "Siti Maryam, S.Kom"}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 08.20", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd"},
            {"Waktu": "08.20 - 10.40", "Mapel": "Ekonomi", "Guru": "Riska Fimiyana, S.E, M.Pd"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"},
            {"Waktu": "13.00 - 14.20", "Mapel": "Matematika", "Guru": "Anita Risbianti, S.Pd"},
            {"Waktu": "14.20 - 15.00", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 08.20", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"},
            {"Waktu": "08.20 - 09.40", "Mapel": "Ekonomi", "Guru": "Riska Fimiyana, S.E, M.Pd"},
            {"Waktu": "10.00 - 11.20", "Mapel": "Geografi", "Guru": "Juli Murtini, S.Pd"},
            {"Waktu": "11.20 - 13.40", "Mapel": "PKn", "Guru": "Ernie, S.Pd"},
            {"Waktu": "13.40 - 15.00", "Mapel": "Fisika", "Guru": "Idham Khalid, S.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "08.10 - 09.20", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"},
            {"Waktu": "09.40 - 10.50", "Mapel": "Bahasa Inggris", "Guru": "Lilis Umijati Surjaningsih"},
            {"Waktu": "10.50 - 11.26", "Mapel": "Informatika", "Guru": "Siti Maryam, S.Kom"}
        ]
    },
    "12-10": {
        "Senin": [
            {"Waktu": "07.00 - 07.40", "Mapel": "Upacara", "Guru": "Seluruh Siswa"},
            {"Waktu": "07.40 - 09.40", "Mapel": "Fisika", "Guru": "Idham Khalid, S.Pd"},
            {"Waktu": "10.00 - 11.20", "Mapel": "PKWU", "Guru": "Ir. Khusnul Fatimah"},
            {"Waktu": "11.20 - 12.00", "Mapel": "Ekonomi", "Guru": "Riska Fimiyana, S.E, M.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Geografi", "Guru": "Juli Murtini, S.Pd"}
        ],
        "Selasa": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Ekonomi", "Guru": "Riska Fimiyana, S.E, M.Pd"},
            {"Waktu": "08.20 - 10.40", "Mapel": "Matematika", "Guru": "Atik Ikarimawati, S.Pd"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Sejarah", "Guru": "Dra. Sri Sukarni"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Fisika", "Guru": "Idham Khalid, S.Pd"}
        ],
        "Rabu": [
            {"Waktu": "07.00 - 08.20", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "08.20 - 10.40", "Mapel": "PJOK", "Guru": "Gagas Bareb Primadinata S.Pd"},
            {"Waktu": "10.40 - 12.00", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Geografi", "Guru": "Juli Murtini, S.Pd"}
        ],
        "Kamis": [
            {"Waktu": "07.00 - 08.20", "Mapel": "Geografi", "Guru": "Juli Murtini, S.Pd"},
            {"Waktu": "08.20 - 10.40", "Mapel": "PAI", "Guru": "Khoirul Anam, S.Ag"},
            {"Waktu": "10.40 - 12.00", "Mapel": "B. Indonesia", "Guru": "Mutholi'ah, S.Pd"},
            {"Waktu": "13.00 - 15.00", "Mapel": "Bahasa Jepang", "Guru": "Yulia Anggraeni, S.Pd"}
        ],
        "Jumat": [
            {"Waktu": "07.00 - 08.10", "Mapel": "Seni Budaya", "Guru": "Widhi Asmara, S.Pd"},
            {"Waktu": "08.10 - 09.20", "Mapel": "Bahasa Inggris", "Guru": "Ema Sulistiyowati, S.Pd"},
            {"Waktu": "09.40 - 10.50", "Mapel": "PKn", "Guru": "Ernie, S.Pd"},
            {"Waktu": "10.50 - 11.26", "Mapel": "Bahasa Jawa", "Guru": "Sulistin Prasetya, M.Pd"}
        ]
    }
}
# 5. Input Form
c1, c2 = st.columns(2)
with c1:
    pilih_kelas = st.selectbox("Pilih Kelas", opsi_kelas)
with c2:
    pilih_hari = st.selectbox("Pilih Hari", ["Senin", "Selasa", "Rabu", "Kamis", "Jumat" , "Sabtu", "Minggu"])

# Tombol Center
col_tombol_1, col_tombol_2, col_tombol_3 = st.columns([5, 7, 5])
with col_tombol_2:
    klik = st.button("Cek Jadwal Sekarang")

# 6. Output
if klik:
    st.markdown("<br>", unsafe_allow_html=True)
    if pilih_kelas in data_jadwal and pilih_hari in data_jadwal[pilih_kelas]:
        list_jadwal = data_jadwal[pilih_kelas][pilih_hari]
        for item in list_jadwal:
            st.markdown(f"""
                <div class="schedule-card">
                    <div class="time-badge">⏱ {item['Waktu']}</div>
                    <div class="subject-title">{item['Mapel']}</div>
                    <div class="teacher-name">👤 {item['Guru']}</div>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.warning(f"Data untuk {pilih_kelas} hari {pilih_hari} belum tersedia/LIBURRR.")

# 7. Footer
st.markdown("""
    <div style='text-align:center; margin-top:50px; padding:20px; opacity:0.6; font-size:0.8em;'>
         Rafly Ahmad Bayhaqi &
        Decxa Satya Wira Dharma
    </div>
    """, unsafe_allow_html=True)