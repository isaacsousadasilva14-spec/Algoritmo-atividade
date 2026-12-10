
import tkinter as tk
from tkinter import messagebox
import os
from PIL import Image, ImageTk

mangas = [
    {"nome": "Bleach", "autor": "Tite Kubo", "preco": 35.90, "estoque": 5, "imagem": "bleach.jpg"},
    {"nome": "Frieren", "autor": "Kanehito Yamada", "preco": 42.90, "estoque": 4, "imagem": "frieren.jpg"},
    {"nome": "Black Clover", "autor": "Yuki Tabata", "preco": 39.90, "estoque": 6, "imagem": "black_clover.jpg"},
    {"nome": "Death Note", "autor": "Tsugumi Ohba", "preco": 37.90, "estoque": 3, "imagem": "death_note.jpg"},
    {"nome": "One Piece", "autor": "Eiichiro Oda", "preco": 39.90, "estoque": 5, "imagem": "one_piece.jpg"},
    {"nome": "Naruto", "autor": "Masashi Kishimoto", "preco": 34.90, "estoque": 4, "imagem": "naruto.jpg"}
]

janela = tk.Tk()
janela.title("Manga Store")
janela.geometry("950x700")
janela.configure(bg="#101B35")

telas = {}
imagens_catalogo = []

def alternar_tela_cheia(event=None):
    janela.attributes("-fullscreen", not janela.attributes("-fullscreen"))

def sair_tela_cheia(event=None):
    janela.attributes("-fullscreen", False)

janela.bind("<F11>", alternar_tela_cheia)
janela.bind("<Escape>", sair_tela_cheia)

def mostrar_tela(nome):
    for tela in telas.values():
        tela.pack_forget()
    telas[nome].pack(fill="both", expand=True)

def criar_tela(nome):
    tela = tk.Frame(janela, bg="#101B35")
    telas[nome] = tela
    return tela

def carregar_capa(arquivo, tamanho):
    caminho = os.path.join("assets", arquivo)

    if os.path.exists(caminho):
        imagem = Image.open(caminho)
        imagem.thumbnail(tamanho)
        return ImageTk.PhotoImage(imagem)

    return None

def cadastrar_manga():
    nome = entrada_nome.get().strip()
    autor = entrada_autor.get().strip()
    arquivo = entrada_imagem.get().strip()

    try:
        preco = float(entrada_preco.get().replace(",", "."))
        estoque = int(entrada_estoque.get())

        if nome and autor and preco > 0 and estoque >= 0:
            mangas.append({
                "nome": nome,
                "autor": autor,
                "preco": preco,
                "estoque": estoque,
                "imagem": arquivo
            })

            atualizar_catalogo()

            for entrada in [entrada_nome, entrada_autor, entrada_preco, entrada_estoque, entrada_imagem]:
                entrada.delete(0, tk.END)

            messagebox.showinfo("Sucesso", "Mangá cadastrado!")

        else:
            messagebox.showwarning("Aviso", "Verifique os dados!")

    except ValueError:
        messagebox.showerror("Erro", "Preço ou estoque inválido!")

def atualizar_catalogo():
    imagens_catalogo.clear()

    for widget in area_mangas.winfo_children():
        widget.destroy()

    for i, manga in enumerate(mangas):
        card = tk.Frame(area_mangas, bg="#1C2D50", padx=12, pady=12)
        card.grid(row=i // 3, column=i % 3, padx=15, pady=15)

        capa = carregar_capa(manga["imagem"], (125, 175))

        if capa:
            imagens_catalogo.append(capa)
            tk.Label(card, image=capa, bg="#1C2D50").pack(pady=5)
        else:
            tk.Label(
                card,
                text="CAPA\nNÃO\nENCONTRADA",
                width=16,
                height=9,
                bg="#263C65",
                fg="#8BCFE8"
            ).pack(pady=5)

        tk.Label(
            card,
            text=manga["nome"],
            font=("Georgia", 13, "bold"),
            bg="#1C2D50",
            fg="#8BCFE8"
        ).pack(pady=5)

        tk.Label(
            card,
            text=f"R$ {manga['preco']:.2f}",
            bg="#1C2D50",
            fg="white"
        ).pack()

        tk.Button(
            card,
            text="Ver mangá",
            command=lambda item=manga: abrir_manga(item),
            bg="#31558A",
            fg="white",
            width=15
        ).pack(pady=8)

def abrir_manga(manga):
    detalhe = tk.Toplevel(janela)
    detalhe.title(manga["nome"])
    detalhe.geometry("500x550")
    detalhe.configure(bg="#101B35")

    tk.Label(
        detalhe,
        text=manga["nome"],
        font=("Georgia", 24, "bold"),
        bg="#101B35",
        fg="#8BCFE8"
    ).pack(pady=15)

    capa = carregar_capa(manga["imagem"], (200, 280))

    if capa:
        detalhe.capa = capa
        tk.Label(detalhe, image=capa, bg="#101B35").pack(pady=10)
    else:
        tk.Label(
            detalhe,
            text="Imagem não encontrada",
            bg="#263C65",
            fg="white",
            width=25,
            height=8
        ).pack(pady=10)

    tk.Label(
        detalhe,
        text=f"Autor: {manga['autor']}",
        bg="#101B35",
        fg="white",
        font=("Arial", 12)
    ).pack(pady=5)

    tk.Label(
        detalhe,
        text=f"Preço: R$ {manga['preco']:.2f}",
        bg="#101B35",
        fg="#8BCFE8",
        font=("Arial", 14, "bold")
    ).pack(pady=5)

    estoque_label = tk.Label(
        detalhe,
        text=f"Estoque disponível: {manga['estoque']}",
        bg="#101B35",
        fg="white"
    )
    estoque_label.pack(pady=5)

    def vender():
        if manga["estoque"] > 0:
            manga["estoque"] -= 1
            estoque_label.config(text=f"Estoque disponível: {manga['estoque']}")
            atualizar_catalogo()
            messagebox.showinfo("Venda", "Venda realizada com sucesso!")
        else:
            messagebox.showwarning("Estoque", "Mangá indisponível!")

    def excluir():
        mangas.remove(manga)
        atualizar_catalogo()
        detalhe.destroy()
        messagebox.showinfo("Sucesso", "Mangá removido!")

    tk.Button(
        detalhe,
        text="Comprar mangá",
        command=vender,
        width=22,
        bg="#31558A",
        fg="white"
    ).pack(pady=8)

    tk.Button(
        detalhe,
        text="Excluir mangá",
        command=excluir,
        width=22
    ).pack(pady=5)

home = criar_tela("Home")

tk.Label(
    home,
    text="MANGA STORE",
    font=("Georgia", 38, "bold"),
    bg="#101B35",
    fg="#8BCFE8"
).pack(pady=70)

tk.Label(
    home,
    text="SEU UNIVERSO DE MANGÁS EM UM SÓ LUGAR",
    font=("Arial", 12),
    bg="#101B35",
    fg="white"
).pack(pady=10)

tk.Button(
    home,
    text="Acessar catálogo",
    width=25,
    command=lambda: [atualizar_catalogo(), mostrar_tela("Catalogo")]
).pack(pady=15)

tk.Button(
    home,
    text="Cadastrar mangá",
    width=25,
    command=lambda: mostrar_tela("Cadastro")
).pack(pady=10)

tk.Label(
    home,
    text="F11: Tela cheia | ESC: Sair da tela cheia",
    bg="#101B35",
    fg="#8BCFE8"
).pack(side="bottom", pady=20)

cadastro = criar_tela("Cadastro")

tk.Label(
    cadastro,
    text="CADASTRAR MANGÁ",
    font=("Georgia", 25),
    bg="#101B35",
    fg="#8BCFE8"
).pack(pady=25)

campos = [
    ("Nome:", "nome"),
    ("Autor:", "autor"),
    ("Preço:", "preco"),
    ("Estoque:", "estoque"),
    ("Imagem (ex: bleach.jpg):", "imagem")
]

for texto, campo in campos:
    tk.Label(cadastro, text=texto, bg="#101B35", fg="white").pack()
    entrada = tk.Entry(cadastro, width=35)
    entrada.pack(pady=5)

    if campo == "nome":
        entrada_nome = entrada
    elif campo == "autor":
        entrada_autor = entrada
    elif campo == "preco":
        entrada_preco = entrada
    elif campo == "estoque":
        entrada_estoque = entrada
    else:
        entrada_imagem = entrada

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
    font=("Georgia", 25, "bold"),
    bg="#101B35",
    fg="#8BCFE8"
).pack(pady=20)

conteudo = tk.Frame(catalogo, bg="#101B35")
conteudo.pack(fill="both", expand=True, padx=20, pady=10)

canvas = tk.Canvas(conteudo, bg="#101B35", highlightthickness=0)
barra = tk.Scrollbar(conteudo, orient="vertical", command=canvas.yview)
area_mangas = tk.Frame(canvas, bg="#101B35")

area_mangas.bind(
    "<Configure>",
    lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=area_mangas, anchor="nw")
canvas.configure(yscrollcommand=barra.set)

canvas.pack(side="left", fill="both", expand=True)
barra.pack(side="right", fill="y")

tk.Button(
    catalogo,
    text="Voltar",
    command=lambda: mostrar_tela("Home")
).pack(pady=10)

atualizar_catalogo()
mostrar_tela("Home")

janela.mainloop()
