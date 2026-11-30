# GRUPO: P13H
import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

class LivrariaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Livraria Online - Grupo P13H")
        self.root.geometry("850x600")
        
        # Carregar dados usando a vossa lógica de ficheiros
        self.livros = self.abrir_separar_livros()
        self.promocoes = self.abrir_separar_promocoes()
        self.carrinho = [] # Lista de dicionários: {"codigo": ..., "quantidade": ...}
        
        # Criar Estrutura de Abas (Notebook)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Abas da Aplicação
        self.frame_catalogo = ttk.Frame(self.notebook)
        self.frame_carrinho = ttk.Frame(self.notebook)
        self.frame_fatura = ttk.Frame(self.notebook)
        
        self.notebook.add(self.frame_catalogo, text="1. Catálogo e Filtros")
        self.notebook.add(self.frame_carrinho, text="2. Carrinho de Compras")
        self.notebook.add(self.frame_fatura, text="3. Pagamento e Fatura")
        
        # Construir o conteúdo de cada aba
        self.setup_catalogo_tab()
        self.setup_carrinho_tab()
        self.setup_fatura_tab()
        
        # Protocolo para fechar a janela e guardar o stock (requisito do enunciado)
        self.root.protocol("WM_DELETE_WINDOW", self.sair_e_guardar)

    def abrir_separar_livros(self):
        biblioteca = Path(__file__).resolve().parent / "livros.txt"
        livros = {}
        if not biblioteca.exists():
            return livros
        with biblioteca.open("r", encoding="utf-8") as f:
            for num_linha, linha in enumerate(f, start=1):
                linha = linha.strip()
                if not linha:
                    continue
                partes = linha.split(";")
                if partes[0].lower() in ("codigo", "código", "isbn"):
                    continue
                if len(partes) < 6:
                    continue
                codigo = partes[0].strip()
                livros[codigo] = {
                    "linha": num_linha,
                    "titulo": partes[1].strip(),
                    "autor": partes[2].strip(),
                    "genero": partes[3].strip(),
                    "preco": float(partes[4].strip()),
                    "quantidade": int(partes[5].strip()),
                }
        return livros

    def abrir_separar_promocoes(self):
        f_promo = Path(__file__).resolve().parent / "promocoes.txt"
        promocoes = {}
        if not f_promo.exists():
            return promocoes
        with f_promo.open("r", encoding="utf-8") as f:
            for linha in f:
                linha = linha.strip()
                if not linha:
                    continue
                partes = linha.split(";")
                if partes[0].lower() in ("genero", "género"):
                    continue
                if len(partes) == 2:
                    genero = partes[0].strip()
                    desconto = float(partes[1].strip())
                    promocoes[genero] = desconto
        return promocoes

    def setup_catalogo_tab(self):
        # Título e Filtros
        lbl = ttk.Label(self.frame_catalogo, text="Catálogo de Livros Disponíveis", font=("Arial", 12, "bold"))
        lbl.pack(pady=5)
        
        frame_pesquisa = ttk.Frame(self.frame_catalogo)
        frame_pesquisa.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(frame_pesquisa, text="Filtrar por Género/Autor/Título:").pack(side="left", padx=5)
        self.filtro_entry = ttk.Entry(frame_pesquisa, width=25)
        self.filtro_entry.pack(side="left", padx=5)
        
        btn_filtrar = ttk.Button(frame_pesquisa, text="Filtrar", command=self.atualizar_tabela_catalogo)
        btn_filtrar.pack(side="left", padx=5)
        
        btn_limpar = ttk.Button(frame_pesquisa, text="Mostrar Todos", command=self.limpar_filtro)
        btn_limpar.pack(side="left", padx=5)
        
        # Tabela (Treeview)
        cols = ("Código", "Título", "Autor", "Género", "Preço (€)", "Stock")
        self.tree_catalogo = ttk.Treeview(self.frame_catalogo, columns=cols, show="headings", height=14)
        for col in cols:
            self.tree_catalogo.heading(col, text=col)
            self.tree_catalogo.column(col, width=120)
        self.tree_catalogo.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.atualizar_tabela_catalogo()
        
        # Controlo para Adicionar ao Carrinho
        frame_acao = ttk.Frame(self.frame_catalogo)
        frame_acao.pack(fill="x", padx=10, pady=10)
        
        ttk.Label(frame_acao, text="Quantidade pretendida:").pack(side="left", padx=5)
        self.spin_qtd = ttk.Spinbox(frame_acao, from_=1, to=100, width=5)
        self.spin_qtd.set(1)
        self.spin_qtd.pack(side="left", padx=5)
        
        btn_add = ttk.Button(frame_acao, text="Adicionar ao Carrinho", command=self.adicionar_ao_carrinho)
        btn_add.pack(side="left", padx=15)

    def atualizar_tabela_catalogo(self):
        for item in self.tree_catalogo.get_children():
            self.tree_catalogo.delete(item)
            
        termo = self.filtro_entry.get().strip().lower()
        
        for codigo, dados in self.livros.items():
            if termo and termo not in dados["titulo"].lower() and termo not in dados["autor"].lower() and termo not in dados["genero"].lower():
                continue
            self.tree_catalogo.insert("", "end", values=(
                codigo, 
                dados["titulo"], 
                dados["autor"], 
                dados["genero"], 
                f"{dados['preco']:.2f}", 
                dados["quantidade"]
            ))

    def limpar_filtro(self):
        self.filtro_entry.delete(0, tk.END)
        self.atualizar_tabela_catalogo()

    def adicionar_ao_carrinho(self):
        selecao = self.tree_catalogo.selection()
        if not selecao:
            messagebox.showwarning("Aviso", "Por favor, selecione um livro na tabela.")
            return
            
        item_vals = self.tree_catalogo.item(selecao[0], "values")
        codigo = item_vals[0]
        try:
            qtd_pedida = int(self.spin_qtd.get())
        except ValueError:
            messagebox.showerror("Erro", "Quantidade inválida.")
            return
            
        livro = self.livros[codigo]
        qtd_no_carrinho = sum(item["quantidade"] for item in self.carrinho if item["codigo"] == codigo)
        
        if qtd_pedida + qtd_no_carrinho > livro["quantidade"]:
            messagebox.showerror("Erro de Stock", f"Stock insuficiente! Disponível em stock: {livro['quantidade']}")
            return
            
        encontrado = False
        for item in self.carrinho:
            if item["codigo"] == codigo:
                item["quantidade"] += qtd_pedida
                encontrado = True
                break
        if not encontrado:
            self.carrinho.append({"codigo": codigo, "quantidade": qtd_pedida})
            
        messagebox.showinfo("Sucesso", f"Livro '{livro['titulo']}' adicionado ao carrinho!")
        self.atualizar_tabela_carrinho()

    def setup_carrinho_tab(self):
        lbl = ttk.Label(self.frame_carrinho, text="O seu Carrinho de Compras", font=("Arial", 12, "bold"))
        lbl.pack(pady=5)
        
        cols = ("Código", "Título", "Género", "Preço Unit.", "Quantidade", "Subtotal")
        self.tree_carrinho = ttk.Treeview(self.frame_carrinho, columns=cols, show="headings", height=14)
        for col in cols:
            self.tree_carrinho.heading(col, text=col)
        self.tree_carrinho.pack(fill="both", expand=True, padx=10, pady=5)
        
        btn_limpar = ttk.Button(self.frame_carrinho, text="Esvaziar Carrinho", command=self.limpar_carrinho)
        btn_limpar.pack(pady=10)

    def atualizar_tabela_carrinho(self):
        for item in self.tree_carrinho.get_children():
            self.tree_carrinho.delete(item)
            
        for item in self.carrinho:
            codigo = item["codigo"]
            qtd = item["quantidade"]
            livro = self.livros[codigo]
            
            desconto = self.promocoes.get(livro["genero"], 0.0)
            preco_efetivo = livro["preco"] * (1 - desconto / 100)
            subtotal = preco_efetivo * qtd
            
            self.tree_carrinho.insert("", "end", values=(
                codigo,
                livro["titulo"],
                livro["genero"],
                f"{livro['preco']:.2f}€",
                qtd,
                f"{subtotal:.2f}€"
            ))

    def limpar_carrinho(self):
        self.carrinho = []
        self.atualizar_tabela_carrinho()

    def setup_fatura_tab(self):
        lbl = ttk.Label(self.frame_fatura, text="Emissão de Fatura e Pagamento", font=("Arial", 12, "bold"))
        lbl.pack(pady=5)
        
        self.txt_fatura = tk.Text(self.frame_fatura, height=16, width=90, font=("Courier", 10))
        self.txt_fatura.pack(padx=10, pady=5)
        
        btn_pagar = ttk.Button(self.frame_fatura, text="Finalizar Compra / Emitir Fatura", command=self.finalizar_compra)
        btn_pagar.pack(pady=10)

    def finalizar_compra(self):
        if not self.carrinho:
            messagebox.showwarning("Aviso", "O carrinho está vazio.")
            return
            
        fatura = "=" * 60 + "\n"
        fatura += "                  FATURA / RECIBO - LIVRARIA                  \n"
        fatura += "=" * 60 + "\n"
        fatura += f"{'Título':<25} | {'Qtd':<4} | {'Preço U.':<8} | {'Desc.':<6} | {'Total':<8}\n"
        fatura += "-" * 60 + "\n"
        
        total_geral = 0
        
        for item in self.carrinho:
            codigo = item["codigo"]
            qtd = item["quantidade"]
            livro = self.livros[codigo]
            
            desconto = self.promocoes.get(livro["genero"], 0.0)
            preco_desc = livro["preco"] * (1 - desconto / 100)
            subtotal = preco_desc * qtd
            total_geral += subtotal
            
            livro["quantidade"] -= qtd
            titulo_curto = livro["titulo"][:24]
            fatura += f"{titulo_curto:<25} | {qtd:<4} | {livro['preco']:6.2f}€ | {desconto:4.1f}% | {subtotal:6.2f}€\n"
            
        fatura += "-" * 60 + "\n"
        fatura += f"VALOR TOTAL A PAGAR: {total_geral:.2f}€\n"
        fatura += "=" * 60 + "\n"
        
        self.txt_fatura.delete("1.0", tk.END)
        self.txt_fatura.insert(tk.END, fatura)
        
        self.guardar_stock_ficheiro()
        self.carrinho = []
        self.atualizar_tabela_carrinho()
        self.atualizar_tabela_catalogo()
        
        messagebox.showinfo("Sucesso", "Compra efetuada com sucesso! Stock atualizado no ficheiro.")

    def guardar_stock_ficheiro(self):
        biblioteca = Path(__file__).resolve().parent / "livros.txt"
        with biblioteca.open("w", encoding="utf-8") as f:
            f.write("codigo;titulo;autor;genero;preco;stock\n")
            for codigo, dados in self.livros.items():
                f.write(f"{codigo};{dados['titulo']};{dados['autor']};{dados['genero']};{dados['preco']};{dados['quantidade']}\n")

    def sair_e_guardar(self):
        if messagebox.askokcancel("Sair", "Pretende sair da aplicação?"):
            self.guardar_stock_ficheiro()
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = LivrariaGUI(root)
    root.mainloop()

#alfabeto = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm','n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']