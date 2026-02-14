import tkinter as tk
from tkinter import messagebox

class BasitYapayZeka:
    def __init__(self):
        self.sorular = {
            "merhaba": "Merhaba Selam Kaya",
            "bugün hava nasıl": "Soguk",
            "selam kimdir":" Selam Kaya yaratıcımdır. ",
            "6 kere 4":"24",
            "6":"30"
        }
    
    def cevap_ver(self, soru):
        soru = soru.lower()
        return self.sorular.get(soru, "Bu soruya verilecek cevap henüz oluşturulmadı.")

def gonder():
    soru = soru_input.get()
    cevap = yapay_zeka.cevap_ver(soru)
    messagebox.showinfo("Cevap", cevap)
    soru_input.delete(0, tk.END)


yapay_zeka = BasitYapayZeka()


root = tk.Tk()
root.title("SelamGPT")


title_label = tk.Label(root, text="SelamGPT", font=("Arial", 18))
title_label.pack(pady=10)


soru_input = tk.Entry(root, width=50, font=("Arial", 14))
soru_input.pack(pady=10)

send_button = tk.Button(root, text="Gönder", font=("Arial", 14), command=gonder)
send_button.pack(pady=10)


root.mainloop()
