import tkinter as tk
from tkinter import ttk

def tampilkan(frame):
    frame.tkraise()

window=tk.Tk()
window.title('Aplikasi Pengisian Absensi Siswa')
window.geometry('1000x600')
datasis=[]


login=tk.Frame(window, bg='#b2d5ff')
mainmenu=tk.Frame(window, bg='#d5f0b2')
hal1=tk.Frame(window, bg='#fff5b2')
halsee=tk.Frame(window)
halsear=tk.Frame(window)
halhasil=tk.Frame(window, bg='#d5f0b2')  


labellog=tk.Label(login, text='Login Akun', font=('Poppin',30,'bold'), bg='#b2d5ff')
labellog.pack(pady=10)

labelnalog=tk.Label(login, text='Username', font=('Poppin',20), bg='#b2d5ff')
labelnalog.pack()
entrynalog=tk.Entry(login)
entrynalog.pack(pady=10)

labelpw=tk.Label(login, text='Password', font=('Poppin',20), bg='#b2d5ff')
labelpw.pack()
entrypw=tk.Entry(login, show='*')
entrypw.pack(pady=10)

labelerror=tk.Label(login, text='', bg='#b2d5ff', fg='red')
labelerror.pack()

def loginhehe():
    namalog=entrynalog.get()
    pw=entrypw.get()
    if not namalog or not pw:
        labelerror.config(text='Semua data harus diisi!')
    elif namalog.lower() == 'siswa' and pw == '1234':
        labelerror.config(text='')
        tampilkan(mainmenu)  
    else:
        labelerror.config(text='PASSWORD ATAU NAMA SALAH!')

butkehal1=tk.Button(login, text='Login', font=('Poppin',14), command=loginhehe)
butkehal1.pack(pady=20)


labelmenu=tk.Label(mainmenu, text='MAIN MENU', font=('Poppin', 24, 'bold'), bg='#d5f0b2')
labelmenu.pack(pady=50)

framemenu=tk.Frame(mainmenu, bg='#d5f0b2')
framemenu.pack(pady=20)

btn_input=tk.Button(framemenu, text='Form Input Data', font=('Roboto',14),width=20, command=lambda: tampilkan(hal1))
btn_input.pack(pady=10)

btn_lihat=tk.Button(framemenu, text='Lihat Data', font=('Roboto',14),width=20, command=lambda: [tampilkan(halsee), tampildata()])
btn_lihat.pack(pady=10)

btn_cari=tk.Button(framemenu, text='Cari Data', font=('Roboto',14),width=20, command=lambda: tampilkan(halsear))
btn_cari.pack(pady=10)

btn_total=tk.Button(framemenu, text='Total Kehadiran', font=('Roboto',14),width=20, command=lambda: tampilkan(halhasil))
btn_total.pack(pady=10)


labelmaintitle=tk.Label(hal1, text='Form Pengisian Absensi Siswa', font=('Poppin',14,'bold'), bg='#fff5b2')
labelmaintitle.pack(pady=10)

labelnama=tk.Label(hal1, text='Nama:', font=('Roboto',14), bg='#fff5b2')
labelnama.pack()
entrynama1=tk.Entry(hal1)
entrynama1.pack(ipadx=50)

labelusia=tk.Label(hal1, text='Usia:', font=('Roboto',14), bg='#fff5b2')
labelusia.pack()
entryus1=tk.Entry(hal1)
entryus1.pack(ipadx=50)

kel=tk.Label(hal1, text='Pilih Kelas:', font=('Roboto',12), bg='#fff5b2')
kel.pack(pady=5)
kelas_var=tk.StringVar()
kelcombo=ttk.Combobox(hal1, textvariable=kelas_var, values=['X','XI','XII'], state='readonly')
kelcombo.pack(pady=5)

labstat1=tk.Label(hal1, text="Status Kehadiran:", font=('Roboto',14), bg='#fff5b2')
labstat1.pack()
status=tk.StringVar(value="Hadir")
framestat=tk.Frame(hal1, bg='#fff5b2')
framestat.pack()

radhad=tk.Radiobutton(framestat, text="Hadir", variable=status, value="Hadir", bg='#fff5b2', activebackground='#fff5b2')
radhad.pack(side='left')
radiz=tk.Radiobutton(framestat, text="Izin", variable=status, value="Izin", bg='#fff5b2', activebackground='#fff5b2')
radiz.pack(side='left')
radalfa=tk.Radiobutton(framestat, text="Alfa", variable=status, value="Alfa", bg='#fff5b2', activebackground='#fff5b2')
radalfa.pack(side='left')

labna1=tk.Label(hal1, text='', bg='#fff5b2')
labna1.pack()
labus1=tk.Label(hal1, text='', bg='#fff5b2')
labus1.pack()

def data1():
    nama=entrynama1.get()
    usia=entryus1.get()
    kelas=kelcombo.get()
    if not nama or not usia or not kelas or not status.get():
        labna1.config(text='Semua data harus diisi!', fg='red')
        return
    elif not usia.isdigit():
        labna1.config(text='Usia harus diisi angka', fg='red')
        return
    datasis.append((nama, usia, kelas, status.get()))
    labna1.config(text='Data berhasil disimpan!', fg='green')
    entrynama1.delete(0, tk.END)
    entryus1.delete(0, tk.END)
    kelcombo.set('')
    status.set('Hadir')

framebut=tk.Frame(hal1, bg='#fff5b2')
framebut.pack(pady=10)
butsave=tk.Button(framebut, text='Simpan Data', font=('Roboto',12), command=data1)
butsave.pack(pady=10)


def tampildata():
    for i in tree.get_children():
        tree.delete(i)
    for i, item in enumerate(datasis):
        tree.insert(parent='', index='end', iid=i, text='', values=item)

butback=tk.Button(hal1, text='Kembali ke Main Menu', command=lambda: tampilkan(mainmenu))
butback.pack(pady=10)




tree=ttk.Treeview(halsee)
tree['columns'] = ('Nama','Usia','Kelas','Status')
tree.column('#0', width=0, stretch=tk.NO)
tree.column('Nama', anchor=tk.W, width=300)
tree.column('Usia', anchor=tk.CENTER, width=100)
tree.column('Kelas', anchor=tk.CENTER, width=100)
tree.column('Status', anchor=tk.CENTER, width=300)
tree.heading('#0', text='', anchor=tk.CENTER)
tree.heading('Nama', text='Nama', anchor=tk.CENTER)
tree.heading('Usia', text='Usia', anchor=tk.CENTER)
tree.heading('Kelas', text='Kelas', anchor=tk.CENTER)
tree.heading('Status', text='Status', anchor=tk.CENTER)
tree.pack(pady=20)

butback=tk.Button(halsee, text='Kembali ke Main Menu', command=lambda: tampilkan(mainmenu))
butback.pack(pady=10)

labelsear=tk.Label(halsear, text='Masukkan Nama:', font=('Roboto',12))
labelsear.pack(pady=5)
entrysear=tk.Entry(halsear)
entrysear.pack(pady=5)
treesear=ttk.Treeview(halsear)
treesear['columns'] = ('Nama','Usia','Kelas','Status')
treesear.column('#0', width=0, stretch=tk.NO)
treesear.column('Nama', anchor=tk.W, width=200)
treesear.column('Usia', anchor=tk.W, width=300)
treesear.column('Kelas', anchor=tk.CENTER, width=100)
treesear.column('Status', anchor=tk.W, width=300)
treesear.heading('#0', text='', anchor=tk.W)
treesear.heading('Nama', text='Nama', anchor=tk.W)
treesear.heading('Usia', text='Usia', anchor=tk.CENTER)
treesear.heading('Kelas', text='Kelas', anchor=tk.W)
treesear.heading('Status', text='Status', anchor=tk.W)
treesear.pack(pady=20)

def cari_data(keyword):
    keyword=keyword.lower()
    for item in treesear.get_children():
        treesear.delete(item)
    for i, (nama, usia, kelas, stat) in enumerate(datasis):
        if keyword in nama.lower():
            treesear.insert(parent='', index='end', iid=i, text='', values=(nama, usia, kelas, stat))
    entrysear.delete(0, tk.END)

butcar=tk.Button(halsear, text='Cari', font=('Roboto',12), command=lambda: cari_data(entrysear.get()))
butcar.pack(pady=5)
butkembali=tk.Button(halsear, text='Kembali ke Main Menu', command=lambda: tampilkan(mainmenu))
butkembali.pack(pady=10)


labelhasil=tk.Label(halhasil, text='Total Kehadiran', font=('Poppin',18,'bold'), bg='#d5f0b2')
labelhasil.pack(pady=20)
labelpersen=tk.Label(halhasil, text='', font=('Roboto',14), bg='#d5f0b2')
labelpersen.pack(pady=10)

def hitung_kehadiran():
    total=len(datasis)
    hadir=sum(1 for x in datasis if x[3]=='Hadir')
    persen=(hadir/total*100) if total>0 else 0
    labelpersen.config(text=f'Hadir: {hadir}/{total} siswa ({persen:.2f}%)')

buthitung=tk.Button(halhasil, text='Hitung Kehadiran', font=('Roboto',12), command=hitung_kehadiran)
buthitung.pack(pady=10)
butback2=tk.Button(halhasil, text='Kembali ke Main Menu', command=lambda: tampilkan(mainmenu))
butback2.pack(pady=10)


for frame in (login, mainmenu, hal1, halsee, halsear, halhasil):
    frame.place(x=0, y=0, relwidth=1, relheight=1)

tampilkan(login)
window.mainloop()
