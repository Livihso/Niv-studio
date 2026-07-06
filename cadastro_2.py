from tkinter import *
from tkinter import ttk
from tkinter import messagebox

import tkinter as tk
from procurar import abrir_procurar


def carregar():

    try:

        with open("produtos.txt", "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                dados = linha.strip().split(";")

                tabela.insert("", END, values=dados)

    except FileNotFoundError:

        pass



# =========================
# FUNÇÃO CADASTRAR
# =========================
def cadastrar():
    nome = entry_nome.get().strip()
    emprestado = combo_emprestado.get()
    preco = entry_preco.get()
    categoria = combo_categoria.get()
   
    if nome == "" or emprestado == "" or preco == "" or categoria == "":
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return

    try:
        # 
        pre = float(preco)
           
        tabela.insert('', END, values=(nome, emprestado, f"{pre:.1f}", categoria))
        messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!")
        with open("produtos.txt", "a", encoding="utf-8") as arquivo:

            arquivo.write(f"{nome};{emprestado};{preco};{categoria};\n")

        limpar()
       
    except ValueError:
        messagebox.showerror("Erro", "O preço tem que ser em valores numéricos (use ponto em vez de vírgula)!")



# =========================
# FUNÇÃO LIMPAR
# =========================
def limpar():
    entry_nome.delete(0, END)
    combo_categoria.set("")
    entry_preco.delete(0, END)
    combo_emprestado.set("")


# =========================
# JANELA PRINCIPAL
# =========================
janela = Tk()
janela.title("Sistema de estoque")
janela.geometry("1100x600") 
janela.configure(bg="#6d1716")


# =========================
# TÍTULO
# =========================
titulo = Label(
    janela,
    text="Cadastro do estoque da loja de Niv Studio",
    font=("Arial", 22, "bold"),
    bg="#6d1716",
    fg="white"
)
titulo.pack(pady=20)



# =========================
# FRAME FORMULÁRIO
# =========================
frame_form = Frame(janela, bg="#6d1716")
frame_form.pack(padx=20, pady=10, fill="x")

# Nome
label_nome = Label(frame_form, text="Nome do disco", font=("Arial", 12), bg="#6d1716", fg="white")
label_nome.grid(row=0, column=0, padx=10, pady=10)
entry_nome = Entry(frame_form, font=("Arial", 12), width=25)
entry_nome.grid(row=1, column=0, padx=10, pady=5)

# Emprestimo
label_emprestado = Label(frame_form, text="Emprestado", font=("Arial", 12), bg="#6d1716", fg="white")
label_emprestado.grid(row=0, column=1, padx=10, pady=10)
combo_emprestado = ttk.Combobox(frame_form, font=("Arial", 12), width=15, state="readonly")
combo_emprestado['values'] = ('Sim', 'Não',)
combo_emprestado.grid(row=1, column=1, padx=10, pady=5)

# Preço
label_preco = Label(frame_form, text="Preço", font=("Arial", 12), bg="#6d1716", fg="white")
label_preco.grid(row=0, column=2, padx=10, pady=10)
entry_preco = Entry(frame_form, font=("Arial", 12), width=12)
entry_preco.grid(row=1, column=2, padx=10, pady=5)

# Categoria
label_categoria = Label(frame_form, text="Categoria", font=("Arial", 12), bg="#6d1716", fg="white")
label_categoria.grid(row=0, column=3, padx=10, pady=10)
combo_categoria = ttk.Combobox(frame_form, font=("Arial", 12), width=15, state="readonly")
combo_categoria['values'] = ('Rock', 'MPB', 'Pop', 'Reggie', 'Jazz')
combo_categoria.grid(row=1, column=3, padx=10, pady=5)



# =========================
# BOTÕES
# =========================
frame_botoes = Frame(janela, bg="#6d1716")
frame_botoes.pack(pady=20)

botao_cadastrar = Button(
    frame_botoes, text="Cadastrar", font=("Arial", 12, "bold"),
    bg="#02C205", fg="white", width=15, cursor="hand2", command=cadastrar
)
botao_cadastrar.grid(row=0, column=0, padx=15)

botao_limpar = Button(
    frame_botoes, text="Limpar", font=("Arial", 12, "bold"),
    bg="#ead813", fg="white", width=15, cursor="hand2", command=limpar
)
botao_limpar.grid(row=0, column=1, padx=15)

botao_sair = Button(
    frame_botoes, text="Sair", font=("Arial", 12, "bold"),
    bg="#e50606", fg="white", width=15, cursor="hand2", command=janela.destroy
)
botao_sair.grid(row=0, column=2, padx=15)

#TESTE
botao_spagina = tk.Button(
    text="Abrir cadastro", 
    bg="#940606", fg="white", cursor="hand2", command=abrir_procurar
    )
botao_spagina.pack(padx=20, pady=20)

# =========================
# TABELA
# =========================
frame_tabela = Frame(janela)
frame_tabela.pack(padx=20, pady=20, fill="both", expand=True)

colunas = ('Nome', 'Emprestado', 'Preço', 'Categoria')
tabela = ttk.Treeview(frame_tabela, columns=colunas, show='headings')

for coluna in colunas:
    tabela.heading(coluna, text=coluna)
    tabela.column(coluna, width=130, anchor="center")

tabela.pack(fill='both', expand=True)

carregar()

# =========================
# LOOP PRINCIPAL
# =========================
janela.mainloop()