import tkinter as tk
from tkinter import messagebox
from collections import deque

# KELAS DASAR
class DataStructure:
    def __init__(self, name):
        self.name = name
        self.data = []
    def add(self, item):
        pass
    def remove(self):
        pass
    def size(self):
        return len(self.data)
    def is_empty(self):
        return len(self.data) == 0
    def display(self):
        return str(self.data)
# STACK (INHERITANCE)
class Stack(DataStructure):
    def __init__(self):
        super().__init__("Stack")
    def add(self, item):
        # cek ukuran stack
        if self.size() >= 10:
            return False, "Stack penuh!"
        self.data.append(item)
        return True, f"{item} ditambahkan ke stack"
    def remove(self):
        # cek stack kosong
        if self.is_empty():
            return None, "Stack kosong!"
        item = self.data.pop()
        return item, f"{item} dihapus dari stack"
# QUEUE (INHERITANCE) 
class Queue(DataStructure):
    def __init__(self):
        super().__init__("Queue")
        self.data = deque()
    def add(self, item):
        # cek ukuran queue
        if self.size() >= 10:
            return False, "Queue penuh!"
        self.data.append(item)
        return True, f"{item} ditambahkan ke queue"
    def remove(self):
        # cek queue kosong
        if self.is_empty():
            return None, "Queue kosong!"
        item = self.data.popleft()
        return item, f"{item} dihapus dari queue"

# APLIKASI GUI 
class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Struktur Data - 26")
        self.root.geometry("500x400")
        # Inisialisasi struktur data
        self.stack = Stack()
        self.queue = Queue()
        self.current = self.stack  # struktur aktif
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        # Frame utama
        main = tk.Frame(self.root, padx=20, pady=20)
        main.pack(fill=tk.BOTH, expand=True)
        # Judul
        tk.Label(main, text="APLIKASI STRUKTUR DATA - Kel 26", 
            font=("Arial", 14, "bold")).pack(pady=10)
        # Pilihan struktur data
        frame_pilihan = tk.Frame(main)
        frame_pilihan.pack(pady=10)
        tk.Label(frame_pilihan, text="Pilih: ").pack(side=tk.LEFT)
        self.var_pilihan = tk.StringVar(value="stack")
        # Radio button pilihan
        tk.Radiobutton(frame_pilihan, text="Stack", variable=self.var_pilihan,
                      value="stack", command=self.ganti_struktur).pack(side=tk.LEFT, padx=5)
        tk.Radiobutton(frame_pilihan, text="Queue", variable=self.var_pilihan,
                      value="queue", command=self.ganti_struktur).pack(side=tk.LEFT, padx=5)
        # Label struktur aktif
        self.label_aktif = tk.Label(main, text="[STACK]", 
            font=("Arial", 10, "bold"), fg="blue")
        self.label_aktif.pack(pady=5)
        # Input data
        frame_input = tk.Frame(main)
        frame_input.pack(pady=10)
        tk.Label(frame_input, text="Input data:").pack(side=tk.LEFT)
        self.entry_data = tk.Entry(frame_input, width=20)
        self.entry_data.pack(side=tk.LEFT, padx=5)
        self.entry_data.bind("<Return>", lambda e: self.tambah())
        tk.Button(frame_input, text="Tambah", command=self.tambah).pack(side=tk.LEFT)
        # Tombol operasi
        frame_tombol = tk.Frame(main)
        frame_tombol.pack(pady=10)
        tk.Button(frame_tombol, text="Hapus", command=self.hapus, width=10).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_tombol, text="Reset", command=self.reset, width=10).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_tombol, text="Tampilkan", command=self.tampilkan, width=10).pack(side=tk.LEFT, padx=2)
        # Area tampilan data
        frame_tampil = tk.Frame(main)
        frame_tampil.pack(fill=tk.BOTH, expand=True, pady=10)
        tk.Label(frame_tampil, text="Isi Data:").pack(anchor=tk.W)
        self.text_data = tk.Text(frame_tampil, height=8, width=40)
        self.text_data.pack(fill=tk.BOTH, expand=True)
        # Informasi
        self.label_info = tk.Label(main, text="Total: 0")
        self.label_info.pack()
    
    def ganti_struktur(self):
        # ganti struktur
        if self.var_pilihan.get() == "stack":
            self.current = self.stack
            self.label_aktif.config(text="[STACK]")
        else:
            self.current = self.queue
            self.label_aktif.config(text="[QUEUE]")
        self.update_tampilan()
    
    def tambah(self):
        data = self.entry_data.get().strip()
        # validasi input
        if not data:
            messagebox.showwarning("Peringatan", "Masukkan data!")
            return
        success, msg = self.current.add(data)
        if success:
            self.entry_data.delete(0, tk.END)
            messagebox.showinfo("Berhasil", msg)
        else:
            messagebox.showwarning("Peringatan", msg)
        self.update_tampilan()
    
    def hapus(self):
        item, msg = self.current.remove()
        if item:
            messagebox.showinfo("Berhasil", msg)
        else:
            messagebox.showwarning("Peringatan", msg)
        self.update_tampilan()
    
    def reset(self):
        self.current.data.clear()
        self.update_tampilan()
        messagebox.showinfo("Berhasil", "Data direset!")
    
    def tampilkan(self):
        messagebox.showinfo("Data", f"{self.current.name}:\n{self.current.display()}")
    
    def update_tampilan(self):
        # Kosongkan text widget
        self.text_data.delete(1.0, tk.END)
        # tampilkan semua data
        if self.current.size() > 0:
            if isinstance(self.current, Stack):
                # Stack
                self.text_data.insert(tk.END, "TOP → BOTTOM\n")
                self.text_data.insert(tk.END, "=" * 30 + "\n")
                # tampilkan stack
                for i, item in enumerate(reversed(self.current.data), 1):
                    self.text_data.insert(tk.END, f"{i}. {item}\n")
            else:
                # Queue
                self.text_data.insert(tk.END, "FRONT → REAR\n")
                self.text_data.insert(tk.END, "=" * 30 + "\n")
                # tampilkan queue
                for i, item in enumerate(self.current.data, 1):
                    self.text_data.insert(tk.END, f"{i}. {item}\n")
        else:
            self.text_data.insert(tk.END, "Data kosong\n")
        # Update informasi
        self.label_info.config(text=f"Total: {self.current.size()} item")

# PROGRAM UTAMA
if __name__ == "__main__":
    app = App()
    app.root.mainloop()