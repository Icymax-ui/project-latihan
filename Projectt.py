import tkinter as tk
from tkinter import ttk
window = tk.Tk()
window.title("Aplikasi Data Peserta Didik A1")
window.geometry("450x400")
page1 = ttk.Frame(window)
page2 = ttk.Frame(window)
page3 = ttk.Frame(window)
for frame in (page1, page2, page3):
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)

data = []
def page1():
    page1.tkraise()
def page2():
    page2.tkraise()
def page3():
    page3.tkraise()
def savedata():
    nama=entname.get()
    kelas=entkel.get()
    alamat=entalm.get()

    if nama and kelas and alamat :
        data.append({"nama": nama, "kelas": kelas, "alamat": alamat})
        entname.delete(0, tk.END)
        entkel.delete(0, tk.END)
        entalm.delete(0, tk.END)
        labhasil.config(text="Data berhasil disimpan")
    else:
        labhasil.config(text="Semua data harus di isi")

#hal1
labname=ttk.Label(page1,text="Nama")
labname.pack()
entname=ttk.Entry(page1)
entname.pack()

labkel=ttk.Label(page1,text="Kelas")
labkel.pack()
entkel=ttk.Entry(page1)
entkel.pack()

labalm=ttk.Label(page1,text="Alamat")
labalm.pack()
entalm=ttk.Entry(page1)
entalm.pack()

labhasil=ttk.Label(page1)
labhasil.pack()


savedat=ttk.Button(page1,text="simpan data",command = savedata)
savedat.pack()



page1.tkraise()
window.mainloop()


