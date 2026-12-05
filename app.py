import tkinter as tk
from tkinter import ttk, messagebox
import database

id_selected = None

def format_rupiah(angka):
    return "{:,}".format(angka).replace(",", ".")

def refresh_tabel():
    for baris in tabel.get_children():
        tabel.delete(baris)
    
    list_barang = database.lihat_semua()
    no = 1
    semua_aset = 0

    for item in list_barang:
        hrg_tampil = format_rupiah(item[3])
        semua_aset = semua_aset + (item[3] * item[4])

        if item[4] < 5:
            tabel.insert("", "end", iid=item[0], values=(no, item[1], item[2], hrg_tampil, item[4]), tags=("sedikit",))
        else:
            tabel.insert("", "end", iid=item[0], values=(no, item[1], item[2], hrg_tampil, item[4]))
        no = no + 1

    teks_total.config(text="Total Nilai Stok : Rp " + format_rupiah(semua_aset))

def clear_text():
    global id_selected
    id_selected = None
    in_kode.delete(0, tk.END)
    in_nama.delete(0, tk.END)
    in_harga.delete(0, tk.END)
    in_stok.delete(0, tk.END)

def proses_tambah():
    kd = in_kode.get()
    nm = in_nama.get()
    hrg = in_harga.get().replace(".", "")
    stk = in_stok.get().replace(".", "")

    if kd == "" or nm == "" or hrg == "" or stk == "":
        messagebox.showwarning("Perhatian", "Isi semua kolom dulu ya!")
        return

    try:
        database.input_data(kd, nm, int(hrg), int(stk))
        refresh_tabel()
        clear_text()
        messagebox.showinfo("Berhasil", "Barang sudah masuk ke database")
    except:
        messagebox.showerror("Error", "Harga sama stok harus diisi angka")
        ada = database.cari_kode(kd)
    if ada != None:
        messagebox.showwarning("Perhatian", "Kode barang ini sudah ada, pake kode lain")
        return

def ambil_baris(event):
    global id_selected
    fokus = tabel.focus()
    if fokus:
        id_selected = fokus
        row = tabel.item(fokus, "values")

        in_kode.delete(0, tk.END)
        in_kode.insert(0, row[1])

        in_nama.delete(0, tk.END)
        in_nama.insert(0, row[2])

        in_harga.delete(0, tk.END)
        in_harga.insert(0, row[3])

        in_stok.delete(0, tk.END)
        in_stok.insert(0, row[4])

def proses_edit():
    global id_selected
    if id_selected == None:
        messagebox.showwarning("Perhatian", "Klik dulu barang di tabel yang mau diedit")
        return

    kd = in_kode.get()
    nm = in_nama.get()
    hrg = in_harga.get().replace(".", "")
    stk = in_stok.get().replace(".", "")

    if kd == "" or nm == "" or hrg == "" or stk == "":
        messagebox.showwarning("Perhatian", "Kolom tidak boleh kosong")
        return

    try:
        database.update_data(id_selected, kd, nm, int(hrg), int(stk))
        refresh_tabel()
        clear_text()
        messagebox.showinfo("Berhasil", "Data barang berhasil diganti")
    except:
        messagebox.showerror("Error", "Pastikan harga dan stok berupa angka")
        cek = database.cari_kode(kd)
    if cek != None:
        if str(cek[0]) != str(id_selected):
            messagebox.showwarning("Perhatian", "Kode barang sudah dipakai barang lain!")
            return

def proses_hapus():
    global id_selected
    if id_selected == None:
        messagebox.showwarning("Perhatian", "Pilih barang yang mau dihapus dari tabel")
        return

    tanya = messagebox.askyesno("Konfirmasi", "Yakin data ini mau dihapus?")
    if tanya:
        database.delete_data(id_selected)
        refresh_tabel()
        clear_text()

def proses_cari():
    kunci = in_cari.get()
    for baris in tabel.get_children():
        tabel.delete(baris)

    ketemu = database.search_data(kunci)
    no = 1
    for item in ketemu:
        harga_titik = f"{item[3]:,}".replace(",", ".")
        tabel.insert("", "end", iid=item[0], values=(no, item[1], item[2], harga_titik, item[4]))
        no += 1

app = tk.Tk()
app.title("Stok Barang Warung")
app.geometry("640x530")
app.configure(bg="#f0f4f8")

# pengaturan gaya tabel
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview.Heading", background="#2b3a4a", foreground="white", font=("Segoe UI", 9, "bold"))
style.configure("Treeview", font=("Segoe UI", 9), rowheight=26)

# bagian header atas
header = tk.Frame(app, bg="#2b3a4a", pady=12)
header.pack(fill="x")
tk.Label(header, text="MANAJEMEN STOK BARANG WARUNG", bg="#2b3a4a", fg="white", font=("Segoe UI", 12, "bold")).pack()

# kotak form input
box_input = tk.LabelFrame(app, text=" Input Data Barang ", bg="white", fg="#2b3a4a", font=("Segoe UI", 9, "bold"), padx=15, pady=10)
box_input.pack(padx=15, pady=12, fill="x")

tk.Label(box_input, text="Kode Barang", bg="white", font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", padx=6, pady=5)
in_kode = tk.Entry(box_input, width=32, font=("Segoe UI", 9), relief="solid", bd=1)
in_kode.grid(row=0, column=1, padx=10, pady=5)

tk.Label(box_input, text="Nama Barang", bg="white", font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", padx=6, pady=5)
in_nama = tk.Entry(box_input, width=32, font=("Segoe UI", 9), relief="solid", bd=1)
in_nama.grid(row=1, column=1, padx=10, pady=5)

tk.Label(box_input, text="Harga Jual", bg="white", font=("Segoe UI", 9)).grid(row=2, column=0, sticky="w", padx=6, pady=5)
in_harga = tk.Entry(box_input, width=32, font=("Segoe UI", 9), relief="solid", bd=1)
in_harga.grid(row=2, column=1, padx=10, pady=5)

tk.Label(box_input, text="Jumlah Stok", bg="white", font=("Segoe UI", 9)).grid(row=3, column=0, sticky="w", padx=6, pady=5)
in_stok = tk.Entry(box_input, width=32, font=("Segoe UI", 9), relief="solid", bd=1)
in_stok.grid(row=3, column=1, padx=10, pady=5)

# tombol warna-warni
box_btn = tk.Frame(app, bg="#f0f4f8")
box_btn.pack(pady=4)

tk.Button(box_btn, text="Tambah", width=11, bg="#28a745", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", pady=4, command=proses_tambah).pack(side="left", padx=5)
tk.Button(box_btn, text="Edit", width=11, bg="#007bff", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", pady=4, command=proses_edit).pack(side="left", padx=5)
tk.Button(box_btn, text="Hapus", width=11, bg="#dc3545", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", pady=4, command=proses_hapus).pack(side="left", padx=5)

# kotak pencarian
box_cari = tk.Frame(app, bg="#f0f4f8")
box_cari.pack(pady=8, padx=15, fill="x")

tk.Label(box_cari, text="Cari Barang :", bg="#f0f4f8", font=("Segoe UI", 9, "bold")).pack(side="left", padx=4)
in_cari = tk.Entry(box_cari, width=26, font=("Segoe UI", 9), relief="solid", bd=1)
in_cari.pack(side="left", padx=4)
tk.Button(box_cari, text="Cari", width=8, bg="#495057", fg="white", font=("Segoe UI", 8, "bold"), relief="flat", command=proses_cari).pack(side="left", padx=3)
tk.Button(box_cari, text="Tampil Semua", width=12, bg="#6c757d", fg="white", font=("Segoe UI", 8, "bold"), relief="flat", command=refresh_tabel).pack(side="left", padx=3)

# tabel data
kolom = ("id", "kode", "nama", "harga", "stok")
tabel = ttk.Treeview(app, columns=kolom, show="headings", height=8)

tabel.heading("id", text="No", anchor="center")
tabel.heading("kode", text="Kode", anchor="center")
tabel.heading("nama", text="Nama Barang", anchor="center")
tabel.heading("harga", text="Harga", anchor="center")
tabel.heading("stok", text="Stok", anchor="center")

tabel.column("id", width=40, anchor="center")
tabel.column("kode", width=85, anchor="center")
tabel.column("nama", width=210, anchor="center")
tabel.column("harga", width=110, anchor="center")
tabel.column("stok", width=70, anchor="center")

tabel.tag_configure("sedikit", background="#ffd6d6")

tabel.pack(padx=15, pady=4, fill="both", expand=True)
tabel.bind("<ButtonRelease-1>", ambil_baris)

# bagian bawah (keterangan & total aset)
box_bawah = tk.Frame(app, bg="#f0f4f8")
box_bawah.pack(fill="x", padx=15, pady=8)

tk.Label(box_bawah, text="*Baris merah = stok kurang dari 5", bg="#f0f4f8", fg="#d9534f", font=("Segoe UI", 8, "italic")).pack(side="left")
teks_total = tk.Label(box_bawah, text="Total Nilai Stok : Rp 0", bg="#f0f4f8", fg="#2b3a4a", font=("Segoe UI", 9, "bold"))
teks_total.pack(side="right")

refresh_tabel()
app.mainloop()