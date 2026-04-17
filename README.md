# Sistem Pakar Diagnosa Penyakit THT (GUI Version)

Repository ini dibuat untuk memenuhi **Tugas Praktikum 5: Sistem Pakar 2**. Aplikasi ini adalah Sistem Pakar berbasis GUI (*Graphical User Interface*) yang ditulis menggunakan Python (`tkinter`) untuk mendiagnosis penyakit Telinga Hidung Tenggorokan (THT) berdasarkan gejala yang dialami.

## 📋 Daftar Penyakit yang Ditangani
Sistem memiliki *knowledge base* dari 23 penyakit THT, termasuk:
* Tonsilitis
* Sinusitis (Maksilaris, Frontalis, Edmoidalis, Sfenoidalis)
* Faringitis & Laringitis
* Kanker (Laring, Leher & Kepala, Nafasoring, Tonsil, Leher Metastatik)
* Otitis Media Akut & Barotitis Media
* Meniere, Vertigo Postular, dll.

## 🚀 Cara Menjalankan Program
1. Pastikan Anda sudah menginstal Python 3.x di perangkat Anda. Modul `tkinter` sudah bawaan dari Python, jadi tidak perlu `pip install`.
2. Buka terminal atau *command prompt*.
3. Arahkan ke direktori tempat file Python berada.
4. Jalankan perintah:
   ```bash
   python main_gui.py
5. Saat aplikasi (jendela program) terbuka, klik gejala-gejala yang Anda alami pada daftar yang disediakan (Anda bisa memilih lebih dari satu).
6. Klik tombol Proses Diagnosa untuk melihat hasil kecocokan penyakit melalui pop-up message box.

## 💡 Penjelasan Kode
Program ini menerapkan penalaran Forward Chaining dan diintegrasikan dengan antarmuka grafis tkinter.
- **Struktur Data**: * gejala: Dictionary yang menyimpan referensi kode gejala ("G1", "G2") beserta deskripsinya.
    - penyakit: Dictionary yang menyimpan nama penyakit (key) dan rules kumpulan kode gejala (value array/list).
- **Komponen GUI**: Menggunakan Listbox dengan mode MULTIPLE agar user bisa memilih beberapa gejala sekaligus tanpa mengetik manual.
- **Proses Inferensi (Pencocokan)**:
    1. Sistem membaca indeks pilihan user dari Listbox dan mencocokkannya ke dalam list gejala_valid.
    2. Dilakukan iterasi pada dictionary penyakit menggunakan fungsi set().intersection() untuk mencari irisan/kesamaan gejala.
    3. Program menghitung persentase kecocokan dengan rumus: (Jumlah gejala cocok / Total gejala pada penyakit) * 100.
    4. Hasil diurutkan dan ditampilkan via messagebox.showinfo().