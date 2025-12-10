# Face Recognition Attendance

Projek sistem absensi sederhana berbasis pengenalan wajah (Face Recognition) menggunakan Python.

## 🚀 Fitur
- **Encoding Wajah Otomatis**: Mempelajari wajah dari koleksi foto.
- **Real-time Attendance**: Mendeteksi dan mencatat kehadiran via webcam.
- **Log CSV**: Menyimpan data kehadiran (Nama, Tanggal, Waktu) ke file CSV.

## 🛠️ Instalasi

1. **Clone repository ini**:
   ```bash
   git clone https://github.com/NorpajSucces/Face-Recognition-Absensece
   cd Face-Recognition-Absensece
   ```

2. **Buat environment & install dependency**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```
   > **Catatan**: Jika instalasi `dlib` gagal, pastikan Anda telah menginstall **Visual Studio Build Tools (C++)** atau gunakan file `.whl` pre-compiled.

## 📋 Cara Penggunaan

### 1. Siapkan Data Wajah
Masukkan foto wajah orang yang ingin dikenali ke dalam folder `data/faces/`.  
Format nama file: `nama_orang.jpg` (contoh: `prabskii.jpg`).

### 2. Lakukan Encoding
Jalankan script ini setiap kali ada penambahan data wajah baru:
```bash
python src/encode_faces.py
```

### 3. Mulai Absensi
Jalankan webcam untuk mulai mendeteksi:
```bash
python src/attendance.py
```
tekan `q` untuk keluar.

## 📂 Hasil
Data presensi akan tersimpan otomatis di `data/attendance.csv`.
