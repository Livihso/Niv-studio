from tkinter import *
from tkinter import ttk

def abrir_procurar():
    janela = Toplevel()
    janela.title("Produtos Cadastrados")
    janela.geometry("900x400")

    Label(janela, text="Nome do disco:").pack(pady=5)

    entry_busca = Entry(janela, width=30)
    entry_busca.pack(pady=5)

    colunas = ("Nome", "Emprestado", "Preço", "Categoria")

    tabela = ttk.Treeview(janela, columns=colunas, show="headings")

    for coluna in colunas:
        tabela.heading(coluna, text=coluna)

    tabela.pack(fill="both", expand=True, padx=10, pady=10)

    def carregar_dados(filtro=""):
        # Limpa a tabela
        for item in tabela.get_children():
            tabela.delete(item)

        try:
            with open("produtos.txt", "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    dados = linha.strip().split(";")[:-1]

                    if filtro.lower() in dados[0].lower():
                        tabela.insert("", END, values=dados)

        except FileNotFoundError:
            pass

    def buscar():
        termo = entry_busca.get().strip()
        carregar_dados(termo)
    for coluna in colunas:
     tabela.heading(coluna, text=coluna)
    tabela.column(coluna, width=150, anchor="center")

    Button(
        janela,
        text="Buscar",
        command=buscar
    ).pack(pady=5)

    carregar_dados()