import tkinter as tk
from tkinter import messagebox

# Data Gejala
gejala = {
    "G1": "Nafas abnormal", "G2": "Suara serak", "G3": "Perubahan kulit",
    "G4": "Telinga penuh", "G5": "Nyeri bicara menelan", "G6": "Nyeri tenggorokan",
    "G7": "Nyeri leher", "G8": "Pendarahan hidung", "G9": "Telinga berdenging",
    "G10": "Airliur menetes", "G11": "Perubahan suara", "G12": "Sakit kepala",
    "G13": "Nyeri pinggir hidung", "G14": "Serangan vertigo", "G15": "Getah bening",
    "G16": "Leher bengkak", "G17": "Hidung tersumbat", "G18": "Infeksi sinus",
    "G19": "Beratbadan turun", "G20": "Nyeri telinga", "G21": "Selaput lendir merah",
    "G22": "Benjolan leher", "G23": "Tubuh tak seimbang", "G24": "Bolamata bergerak",
    "G25": "Nyeri wajah", "G26": "Dahi sakit", "G27": "Batuk", "G28": "Tumbuh dimulut",
    "G29": "Benjolan dileher", "G30": "Nyeri antara mata", "G31": "Radang gendang telinga",
    "G32": "Tenggorokan gatal", "G33": "Hidung meler", "G34": "Tuli", "G35": "Mual muntah",
    "G36": "Letih lesu", "G37": "Demam"
}

# Data Penyakit dan Aturannya
penyakit = {
    "Tonsilitis": ["G37", "G12", "G5", "G27", "G6", "G21"],
    "Sinusitis Maksilaris": ["G37", "G12", "G27", "G17", "G33", "G36", "G29"],
    "Sinusitis Frontalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G26"],
    "Sinusitis Edmoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G30", "G13", "G26"],
    "Sinusitis Sfenoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G29", "G7"],
    "Abses Peritonsiler": ["G37", "G12", "G6", "G15", "G2", "G29", "G10"],
    "Faringitis": ["G37", "G5", "G6", "G7", "G15"],
    "Kanker Laring": ["G5", "G27", "G6", "G15", "G2", "G19", "G1"],
    "Deviasi Septum": ["G37", "G17", "G20", "G8", "G18", "G25"],
    "Laringitis": ["G37", "G5", "G15", "G16", "G32"],
    "Kanker Leher & Kepala": ["G5", "G22", "G8", "G28", "G3", "G11"],
    "Otitis Media Akut": ["G37", "G20", "G35", "G31"],
    "Contact Ulcers": ["G5", "G2"],
    "Abses Parafaringeal": ["G5", "G16"],
    "Barotitis Media": ["G12", "G20"],
    "Kanker Nafasoring": ["G17", "G8"],
    "Kanker Tonsil": ["G6", "G29"],
    "Neuronitis Vestibularis": ["G35", "G24"],
    "Meniere": ["G20", "G35", "G14", "G4"],
    "Tumor Syaraf Pendengaran": ["G12", "G34", "G23"],
    "Kanker Leher Metastatik": ["G29"],
    "Osteosklerosis": ["G34", "G9"],
    "Vertigo Postular": ["G24"]
}

def proses_diagnosa():
    # Mengambil indeks yang dipilih dari listbox
    selected_indices = listbox_gejala.curselection()
    
    if not selected_indices:
        messagebox.showwarning("Peringatan", "Silakan pilih minimal satu gejala!")
        return
    
    # Mendapatkan kode gejala yang dipilih
    list_kode_gejala = list(gejala.keys())
    gejala_valid = [list_kode_gejala[i] for i in selected_indices]

    # Menghitung probabilitas
    hasil_diagnosa = []
    for nama_penyakit, aturan_gejala in penyakit.items():
        gejala_cocok = set(gejala_valid).intersection(set(aturan_gejala))
        if len(gejala_cocok) > 0:
            persentase = (len(gejala_cocok) / len(aturan_gejala)) * 100
            hasil_diagnosa.append({
                "penyakit": nama_penyakit,
                "persentase": persentase,
                "cocok": len(gejala_cocok),
                "total": len(aturan_gejala)
            })

    # Mengurutkan dari persentase tertinggi
    hasil_diagnosa = sorted(hasil_diagnosa, key=lambda x: x['persentase'], reverse=True)

    # Menampilkan hasil di Message Box
    if hasil_diagnosa:
        tertinggi = hasil_diagnosa[0]
        teks_hasil = f"DIAGNOSIS UTAMA:\nKemungkinan besar Anda mengalami: {tertinggi['penyakit']}\n"
        teks_hasil += f"Tingkat kecocokan: {tertinggi['persentase']:.2f}% ({tertinggi['cocok']} dari {tertinggi['total']} gejala)\n\n"
        
        teks_hasil += "Kemungkinan Penyakit Lainnya:\n"
        for hasil in hasil_diagnosa[1:5]:
            teks_hasil += f"- {hasil['penyakit']} ({hasil['persentase']:.2f}%)\n"
            
        messagebox.showinfo("Hasil Diagnosa THT", teks_hasil)
    else:
        messagebox.showinfo("Hasil Diagnosa THT", "Penyakit tidak teridentifikasi dari gejala yang dipilih.")

# Konfigurasi Window GUI
root = tk.Tk()
root.title("Sistem Pakar Diagnosa THT")
root.geometry("450x550")
root.resizable(False, False)

# Header
tk.Label(root, text="Sistem Pakar Diagnosa Penyakit THT", font=('Helvetica', 14, 'bold')).pack(pady=10)
tk.Label(root, text="Pilih gejala yang Anda alami (bisa lebih dari satu):").pack()

# Frame untuk Listbox dan Scrollbar
frame_listbox = tk.Frame(root)
frame_listbox.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(frame_listbox)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Listbox dengan fitur Multi-Select
listbox_gejala = tk.Listbox(frame_listbox, selectmode=tk.MULTIPLE, yscrollcommand=scrollbar.set, font=('Helvetica', 10))
for kode, nama in gejala.items():
    listbox_gejala.insert(tk.END, f"{kode} - {nama}")
listbox_gejala.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar.config(command=listbox_gejala.yview)

# Tombol Diagnosa
btn_diagnosa = tk.Button(root, text="Proses Diagnosa", command=proses_diagnosa, bg="#4CAF50", fg="white", font=('Helvetica', 12, 'bold'), pady=5)
btn_diagnosa.pack(pady=20, fill=tk.X, padx=50)

# Menjalankan aplikasi
root.mainloop()