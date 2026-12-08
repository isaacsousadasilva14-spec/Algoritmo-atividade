
import tkinter as tk
from tkinter import messagebox

mangas = [
    {"nome": "Bleach", "autor": "Tite Kubo", "preco": 35.90, "estoque": 5},
    {"nome": "Frieren", "autor": "Kanehito Yamada", "preco": 42.90, "estoque": 4},
    {"nome": "Black Clover", "autor": "Yuki Tabata", "preco": 39.90, "estoque": 6},
    {"nome": "Death Note", "autor": "Tsugumi Ohba", "preco": 37.90, "estoque": 3}
]

janela = tk.Tk()
janela.title("Manga Store")
janela.geometry("650x500")
janela.configure(bg="#17243B")
janela.resizable(False, False)

telas = {}

def mostrar_tela(nome):
    for tela in telas.values():
        tela.pack_forget()
    telas[nome].pack(fill="both", expand=True)

def criar_tela(nome):
    tela = tk.Frame(janela, bg="#17243B")
    telas[nome] = tela
    return tela

def cadastrar_manga():
    nome = entrada_nome.get().strip()
    autor = entrada_autor.get().strip()

    try:
        preco = float(entrada_preco.get())
        estoque = int(entrada_estoque.get())

        if nome != "" and autor != "" and preco > 0 and estoque >= 0:
            mangas.append({
                "nome": nome,
                "autor": autor,
                "preco": preco,
                "estoque": estoque
            })

            atualizar_catalogo()

            entrada_nome.delete(0, tk.END)
            entrada_autor.delete(0, tk.END)
            entrada_preco.delete(0, tk.END)
            entrada_estoque.delete(0, tk.END)

            messagebox.showinfo("Sucesso", "Mangá cadastrado!")

        else:
            messagebox.showwarning("Aviso", "Verifique os dados!")

    except ValueError:
        messagebox.showerror("Erro", "Digite um preço e estoque válidos!")

def atualizar_catalogo():
    lista.delete(0, tk.END)

    for i in range(len(mangas)):
        item = mangas[i]
        lista.insert(
            tk.END,
            f"{item['nome']} | R$ {item['preco']:.2f} | Estoque: {item['estoque']}"
        )

def vender_manga():
    selecionado = lista.curselection()

    if selecionado:
        indice = selecionado[0]

        if mangas[indice]["estoque"] > 0:
            mangas[indice]["estoque"] -= 1
            atualizar_catalogo()
            messagebox.showinfo(
                "Venda realizada",
                f"Você vendeu {mangas[indice]['nome']}!"
            )
        else:
            messagebox.showwarning("Aviso", "Mangá sem estoque!")
    else:
        messagebox.showwarning("Aviso", "Selecione um mangá!")

def excluir_manga():
    selecionado = lista.curselection()

    if selecionado:
        indice = selecionado[0]
        mangas.pop(indice)
        atualizar_catalogo()
        messagebox.showinfo("Sucesso", "Mangá removido!")
    else:
        messagebox.showwarning("Aviso", "Selecione um mangá!")

home = criar_tela("Home")

tk.Label(
    home,
    text="MANGA STORE",
    font=("Georgia", 32, "bold"),
    bg="#17243B",
    fg="#8BCFE8"
).pack(pady=65)

tk.Label(
    home,
    text="Seu universo de mangás em um só lugar!",
    font=("Arial", 12),
    bg="#17243B",
    fg="white"
).pack(pady=10)

tk.Button(
    home,
    text="Cadastrar mangá",
    width=25,
    command=lambda: mostrar_tela("Cadastro")
).pack(pady=12)

tk.Button(
    home,
    text="Acessar catálogo",
    width=25,
    command=lambda: [atualizar_catalogo(), mostrar_tela("Catalogo")]
).pack(pady=12)

cadastro = criar_tela("Cadastro")

tk.Label(
    cadastro,
    text="CADASTRAR MANGÁ",
    font=("Georgia", 24),
    bg="#17243B",
    fg="#8BCFE8"
).pack(pady=25)

tk.Label(cadastro, text="Nome do mangá:", bg="#17243B", fg="white").pack()
entrada_nome = tk.Entry(cadastro, width=35)
entrada_nome.pack(pady=5)

tk.Label(cadastro, text="Autor:", bg="#17243B", fg="white").pack()
entrada_autor = tk.Entry(cadastro, width=35)
entrada_autor.pack(pady=5)

tk.Label(cadastro, text="Preço:", bg="#17243B", fg="white").pack()
entrada_preco = tk.Entry(cadastro, width=35)
entrada_preco.pack(pady=5)

tk.Label(cadastro, text="Quantidade em estoque:", bg="#17243B", fg="white").pack()
entrada_estoque = tk.Entry(cadastro, width=35)
entrada_estoque.pack(pady=5)

tk.Button(
    cadastro,
    text="Cadastrar",
    command=cadastrar_manga,
    width=20
).pack(pady=15)

tk.Button(
    cadastro,
    text="Voltar",
    command=lambda: mostrar_tela("Home")
).pack()

catalogo = criar_tela("Catalogo")

tk.Label(
    catalogo,
    text="CATÁLOGO DE MANGÁS",
    font=("Georgia", 23),
    bg="#17243B",
    fg="#8BCFE8"
).pack(pady=25)

lista = tk.Listbox(catalogo, width=65, height=12)
lista.pack(pady=10)

tk.Button(
    catalogo,
    text="Vender mangá selecionado",
    command=vender_manga,
    width=25
).pack(pady=5)

tk.Button(
    catalogo,
    text="Excluir mangá",
    command=excluir_manga,
    width=25
).pack(pady=5)

tk.Button(
    catalogo,
    text="Voltar",
    command=lambda: mostrar_tela("Home")
).pack(pady=5)

atualizar_catalogo()
mostrar_tela("Home")

janela.mainloop()
