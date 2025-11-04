import tkinter as tk  # menginpor tkinter  
import tkinter.messagebox as msg

top = tk.Tk()  # buat window utama
top.title("Aplikasi Prediksi Prodi Pilihan")  # set judul window
top.geometry("400x400")  # set ukuran window
top.configure(bg="lightblue")  # warna background

judul = tk.Label(top, text="Aplikasi Prediksi Prodi Pilihan", font=("Arial", 10, "bold"), bg="lightblue")
judul.pack(pady=2)

# frame input nilai
frameInput = tk.Frame(top, bg="lightblue")
frameInput.pack()

# list buat simpen entry nilai
daftar_nilai = []

# pake looping for buat bikin 10 input nilai
for i in range(1, 11):
    lbl = tk.Label(frameInput, text=f"Nilai Mata Pelajaran {i}:", bg="lightblue")
    lbl.grid(row=i, column=0, padx=5, pady=3, sticky="w")

    ent = tk.Entry(frameInput, bd=3, width=10)
    ent.grid(row=i, column=1, padx=5, pady=3)
    daftar_nilai.append(ent)

# fungsi tombol hasil prediksi
def hasilPrediksi():
    nilai = []
    for n in daftar_nilai:
        nilai.append(n.get())  # ambil semua nilai dari entry (walau ga dipake)

    # tampilkan hasilnya di messagebox
    msg.showinfo("Hasil Prediksi", "Prodi Teknologi Informasi")

# tombol hasil prediksi
tombol = tk.Button(top, text="Hasil Prediksi", command=hasilPrediksi, bg="white")
tombol.pack(pady=15)

# label buat nampilin hasil juga di bawah (biar keliatan di GUI)
hasil = tk.Label(top, text="Hasil Prediksi Akan Muncul di Sini", bg="lightblue", font=("Arial", 10))
hasil.pack()

# versi tambahan: label update juga
def updateHasil():
    hasil.config(text="Prodi Teknologi Informasi")

btnUpdate = tk.Button(top, text="Tampilkan di Label", command=updateHasil, bg="white")
btnUpdate.pack(pady=5)

top.mainloop()