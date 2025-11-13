#GUI --> GRAPHICAL USER INTERFACE


import tkinter as tk  
from tkinter import ttk  
from tkinter.messagebox import showinfo # message box
from tkinter.messagebox import showwarning # message box
from tkinter.messagebox import showerror # message box
# init
window = tk.Tk()
window.configure(bg="white") #background
window.geometry("300x200")
window.resizable(False,False)
window.title("Say Hi!")
# variabel
NAMA_DEPAN = tk.StringVar() 
NAMA_BELAKANG = tk.StringVar()

#method tombol
def click_button():
    pesan = f" Halo {NAMA_DEPAN.get()}  {NAMA_BELAKANG.get()}, ganteng"
    ribut = "MAJU LU!!!"
    gaje = "otak kau error"
    showinfo(title="wassup",message=pesan)
    showwarning(title="woy",message=ribut) 
    showerror(title="error",message=gaje)

#1.frame input
input_frame = ttk.Frame(window)
# penempatan ada 3 grid,pack,place
input_frame.pack(padx=10,pady=10,fill="y",expand=True) 

#komponen - komponen
#2.label nama depan
label_nama_depan = ttk.Label(input_frame,text="Nama Depan")
label_nama_depan.pack(padx=10,fill="x",expand=True) 
# 3. entry nama depan / masukkan nama depan
nama_depan_entry = ttk.Entry(input_frame,textvariable=NAMA_DEPAN)
nama_depan_entry.pack(padx=10,fill="x",expand=True) 
#4.label nama blkng
label_nama_blkng = ttk.Label(input_frame,text="Nama blkng")
label_nama_blkng.pack(padx=10,fill="x",expand=True) 
# 5. entry nama blkng / masukkan nama blkng
nama_blkng_entry = ttk.Entry(input_frame,textvariable=NAMA_BELAKANG)
nama_blkng_entry.pack(padx=10,fill="x",expand=True) 
# 6. Tombol   
tombol_sapa = ttk.Button(input_frame,text="SAPA",command=click_button)
tombol_sapa.pack(padx=10,pady=10,fill="x",expand=True)
 #main loop windows 
window.mainloop()   # untuk perulangan agar program bisa dijalankan selama belum di close

