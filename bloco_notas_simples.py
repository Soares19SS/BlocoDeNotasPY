import tkinter as tk
from tkinter import filedialog

def abrir_arquivo():
    caminho = filedialog.askopenfilename(defaultextension=".txt",
                                         filetypes=[("Arquivos de texto", "*.txt"), ("Todos", "*.*")])
    if caminho:
        with open(caminho, "r", encoding="utf-8") as f:
            texto.delete("1.0", tk.END)
            texto.insert(tk.END, f.read())

def salvar_arquivo():
    caminho = filedialog.asksaveasfilename(defaultextension=".txt",
                                           filetypes=[("Arquivos de texto", "*.txt"), ("Todos", "*.*")])
    if caminho:
        with open(caminho, "w", encoding="utf-8") as f:
            f.write(texto.get("1.0", tk.END))

# Janela principal
janela = tk.Tk()
janela.title("Bloco de Notas Simples")

# Área de texto
texto = tk.Text(janela, wrap="word")
texto.pack(expand=True, fill="both")

# Menu
menu = tk.Menu(janela)
janela.config(menu=menu)

arquivo_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="Arquivo", menu=arquivo_menu)
arquivo_menu.add_command(label="Abrir", command=abrir_arquivo)
arquivo_menu.add_command(label="Salvar", command=salvar_arquivo)
arquivo_menu.add_separator()
arquivo_menu.add_command(label="Sair", command=janela.quit)

janela.mainloop()