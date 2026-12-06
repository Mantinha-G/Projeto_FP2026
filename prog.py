# GRUPO: P13H
import random
import sys
from pathlib import Path
import unicodedata

print("Bem vindo à livraria de tterminal\nA qualquer e dado momento da experiencia pode optar por ver o seu carrinho escrevendo a letra C no terminal\n")

def main():
    carro=[]
    livros=abrir_separar()

    print("Total de livros carregados:", len(livros))
    print()

    for x in range(1, 51):
        codigo=f"L{x:03d}"

        if codigo in livros:
            print(f"Exemplo {codigo}:", livros[codigo])
            print()

    search_engine(livros, carro)

def search_engine(livros,carro):
    while True:
        print(
            "Seguintes Opções de filtração(escolha o numero no inicio da opção para a escolher):\n"
            "1-Filtrar Alfabeticamente\n"
            "2-Filtrar por Autor\n"
            "3-Filtrar por genero\n"
            "4-Filtrar por preço\n"
            "5-Filtrar por quantidade\n"
            "C-Ver carrinho\n"
            "S-Sair"
        )
        opção=input("Opção escolhida-->").strip().lower()
        resultado=None

        if opção not in {"1", "2", "3", "4", "5", "c", "s"}:
            print("Opção inválida, tente novamente")

        elif opção=="s":
            break

        elif opção=="c":
            ver_carrinho(carro)

        elif opção=="1":
            resultado=filtrar_alfabetiamente(livros,carro)

        elif opção=="2":
            resultado=filtrar_autor(livros,carro)

        elif opção=="3":
            resultado=filtrar_genero(livros,carro)

        elif opção=="4":
            resultado=filtrar_preço(livros,carro)

        else:
            resultado=filtrar_quantidade(livros,carro)

        #se numa funçao o utilizador escolheu sair
        if resultado=="S":
            break

def ver_carrinho(carro):
    print("\nCarrinho:")

    if not carro:
        print("Vazio\n")
        return

    for codigo, quantidade in carro:
        print(f"{codigo} x{quantidade}")

    print()


def pedir_adicionar(livros, carro):
    #pergunta se quer adicionar algum livro dos que foram mostrados
    while True:
        codigo=input("Código do livro a adicionar (Enter para voltar, C-carrinho, S-sair)-->").strip().upper()

        if not codigo:
            return None

        if codigo=="C":
            ver_carrinho(carro)
            continue

        if codigo=="S":
            return "S"

        if codigo not in livros:
            print("Esse código não existe, tente novamente\n")
            continue

        quantidade=input("Quantidade-->").strip()

        if not quantidade.isdigit() or int(quantidade)<=0:
            print("A quantidade tem de ser um numero inteiro maior que 0\n")
            continue

        quantidade=int(quantidade)

        #conta o que ja esta no carrinho deste livro
        ja_no_carro=0

        for item in carro:
            if item[0]==codigo:
                ja_no_carro+=item[1]

        if ja_no_carro+quantidade>livros[codigo]["quantidade"]:
            print(f"Só existem {livros[codigo]['quantidade']} em stock (ja tem {ja_no_carro} no carrinho)\n")
            continue

        carro.append([codigo, quantidade])
        print(f"Adicionado: {livros[codigo]['titulo']} x{quantidade}\n")

def tirar_acentos(texto):
    #passa para minusculas e tira os acentos para comparar "joao" com "João"
    texto=unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c)!="Mn")


def filtrar_autor(livros,carro):
    print("Selecionou: 2-Filtrar por Autor\n")

    while True:
        pesquisa=input("Nome do autor ou parte do nome-->").strip()

        #opção de ver o carrinho
        if pesquisa.lower()=="c":
            ver_carrinho(carro)
            continue
                if pesquisa.lower()=="s":
            return "S"

        #ignora se nao escreveu nada
        if not pesquisa:
            print("Não escreveu nada, tente novamente")
            continue

        encontrados={}

        #procura os livros cujo autor contem o texto escrito
        for codigo, dados in livros.items():
            if tirar_acentos(pesquisa) in tirar_acentos(dados["autor"]):
                encontrados[codigo]=dados

        if not encontrados:
            print(f"Nenhum livro encontrado para '{pesquisa}', tente novamente\n")
            continue

        #mostra os livros encontrados
        print(f"\n{'Código':<8}{'Título':<32}{'Autor':<22}{'Género':<15}{'Preço':>8}{'Qtd':>6}")
        print("-"*91)

        for codigo, dados in encontrados.items():
            print(f"{codigo:<8}{dados['titulo'][:30]:<32}{dados['autor'][:20]:<22}{dados['genero'][:13]:<15}{dados['preco']:>7.2f}€{dados['quantidade']:>6}")

        print(f"\n{len(encontrados)} livro(s) encontrado(s)\n")
        return pedir_adicionar(livros,carro)

def filtrar_genero(livros):
    print("Selecionou: 3-Filtrar por genero\n")

    #lista dos generos que existem no ficheiro, sem repetir
    generos=[]

    for dados in livros.values():
        if dados["genero"] not in generos:
            generos.append(dados["genero"])

    generos.sort()

    while True:
        print("Generos disponiveis:")

        for genero in generos:
            print(f"-{genero}")

        pesquisa=input("Genero ou parte do nome do genero-->").strip()

        #opção de ver o carrinho
        if pesquisa.lower()=="c":
            ver_carrinho(carro)
            continue

        #ignora se nao escreveu nada
        if not pesquisa:
            print("Não escreveu nada, tente novamente\n")
            continue
                if pesquisa.lower()=="s":
            return "S"
        encontrados={}

        #procura os livros cujo genero contem o texto escrito
        for codigo, dados in livros.items():
            if tirar_acentos(pesquisa) in tirar_acentos(dados["genero"]):
                encontrados[codigo]=dados

        if not encontrados:
            print(f"Nenhum livro encontrado para '{pesquisa}', tente novamente\n")
            continue

        #mostra os livros encontrados
        print(f"\n{'Código':<8}{'Título':<32}{'Autor':<22}{'Género':<15}{'Preço':>8}{'Qtd':>6}")
        print("-"*91)

        for codigo, dados in encontrados.items():
            print(f"{codigo:<8}{dados['titulo'][:30]:<32}{dados['autor'][:20]:<22}{dados['genero'][:13]:<15}{dados['preco']:>7.2f}€{dados['quantidade']:>6}")

        print(f"\n{len(encontrados)} livro(s) encontrado(s)\n")
        return encontrados

def filtrar_preço(livros):
    print("Selecionou: 4-Filtrar por preço\n")

    #preco minimo e maximo que existem no ficheiro
    preco_min=min(dados["preco"] for dados in livros.values())
    preco_max=max(dados["preco"] for dados in livros.values())

    print(f"Os precos vao de {preco_min:.2f}€ a {preco_max:.2f}€")
    print("Pode deixar um dos limites vazio (carregue so no Enter) para nao o usar\n")

    while True:
        limite1=input("Preço minimo-->").strip().replace(",", ".")

        #opção de ver o carrinho
        if limite1.lower()=="c":
            ver_carrinho(carro)
            continue
        if limite1.lower()=="s":
            return "S"
        
            

        limite2=input("Preço maximo-->").strip().replace(",", ".")

        if limite2.lower()=="c":
            ver_carrinho(carro)
            continue
        if limite2.lower()=="s":
            return "S"

        #ignora se nao escreveu nada nos dois
        if not limite1 and not limite2:
            print("Não escreveu nada, tente novamente\n")
            continue

        #converte os limites para numeros
        try:
            minimo=float(limite1) if limite1 else preco_min
            maximo=float(limite2) if limite2 else preco_max
        except ValueError:
            print("Os precos têm de ser numeros, tente novamente\n")
            continue

        #garante que o minimo vem antes do maximo
        if minimo>maximo:
            print("O preço minimo tem de ser menor ou igual ao maximo, tente novamente\n")
            continue

        encontrados={}

        #procura os livros cujo preco esta dentro dos limites
        for codigo, dados in livros.items():
            if minimo<=dados["preco"]<=maximo:
                encontrados[codigo]=dados

        if not encontrados:
            print(f"Nenhum livro encontrado entre {minimo:.2f}€ e {maximo:.2f}€, tente novamente\n")
            continue

        #mostra os livros encontrados
        print(f"\n{'Código':<8}{'Título':<32}{'Autor':<22}{'Género':<15}{'Preço':>8}{'Qtd':>6}")
        print("-"*91)

        for codigo, dados in encontrados.items():
            print(f"{codigo:<8}{dados['titulo'][:30]:<32}{dados['autor'][:20]:<22}{dados['genero'][:13]:<15}{dados['preco']:>7.2f}€{dados['quantidade']:>6}")

        print(f"\n{len(encontrados)} livro(s) encontrado(s)\n")
        return encontrados
    
def filtrar_quantidade(livros, carro):
    print("Selecionou: 5-Filtrar por quantidade\n")

    #quantidade minima e maxima que existem no ficheiro
    qtd_min=min(dados["quantidade"] for dados in livros.values())
    qtd_max=max(dados["quantidade"] for dados in livros.values())

    print(f"As quantidades vao de {qtd_min} a {qtd_max}")
    print("Pode deixar um dos limites vazio (carregue so no Enter) para nao o usar\n")

    while True:
        limite1=input("Quantidade minima-->").strip()

        #opções de carrinho e sair
        if limite1.lower()=="c":
            ver_carrinho(carro)
            continue

        if limite1.lower()=="s":
            return "S"

        limite2=input("Quantidade maxima-->").strip()

        if limite2.lower()=="c":
            ver_carrinho(carro)
            continue

        if limite2.lower()=="s":
            return "S"

        #ignora se nao escreveu nada nos dois
        if not limite1 and not limite2:
            print("Não escreveu nada, tente novamente\n")
            continue

        #converte os limites para numeros
        try:
            minimo=int(limite1) if limite1 else qtd_min
            maximo=int(limite2) if limite2 else qtd_max
        except ValueError:
            print("As quantidades têm de ser numeros inteiros, tente novamente\n")
            continue

        #garante que o minimo vem antes do maximo
        if minimo>maximo:
            print("A quantidade minima tem de ser menor ou igual à maxima, tente novamente\n")
            continue

        encontrados={}

        #procura os livros cuja quantidade esta dentro dos limites
        for codigo, dados in livros.items():
            if minimo<=dados["quantidade"]<=maximo:
                encontrados[codigo]=dados

        if not encontrados:
            print(f"Nenhum livro encontrado entre {minimo} e {maximo} unidades, tente novamente\n")
            continue

        #mostra os livros encontrados
        print(f"\n{'Código':<8}{'Título':<32}{'Autor':<22}{'Género':<15}{'Preço':>8}{'Qtd':>6}")
        print("-"*91)

        for codigo, dados in encontrados.items():
            print(f"{codigo:<8}{dados['titulo'][:30]:<32}{dados['autor'][:20]:<22}{dados['genero'][:13]:<15}{dados['preco']:>7.2f}€{dados['quantidade']:>6}")

        print(f"\n{len(encontrados)} livro(s) encontrado(s)\n")

        #deixa adicionar ao carrinho e volta ao engine
        return pedir_adicionar(livros, carro)
    
def filtrar_alfabetiamente():
    #Exemplo de alfabet
     o (caso precise de definir)
    alfabeto = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

    while True:
        print("Selecionou: 1-Filtrar Alfabeticamente\nDe entre este filtro tem as seguintes opções(todo o x e y é exemplo de letra):")
        print("1-Titulos da letra x à y\n2-Titulos que começam com a letra x")

        opção = input("Opção escolhida-->")
        
        if opção not in {"1", "2", "c", "C"}:
            print("Opção inválida, tente novamente")
        else:
            break

    if opção.lower()=="c":
        adicionar_carrinho("Vazio")

    elif opção=="1":
        while True:
            print("Selecionou: 1-Titulos da letra x à y\n")
            letra1=input("Letra do inicio do limite-->")
            letra2=input("Letra do fim do limite-->")
        
            #Correção da condição: verificar se ambas estão no alfabeto
            if letra1 in alfabeto and letra2 in alfabeto:
                print(f"A filtrar entre {letra1} e {letra2}...")
                
                #Exemplo de como percorrer o intervalo no alfabeto
                id1=alfabeto.index(letra1)
                id2=alfabeto.index(letra2)
                
                #Garantir que a ordem está correta
                if idx1<=idx2:
                    letras_validas=alfabeto[id1:id2+1]
                    for letra in letras_validas:
                        print(letra) #Aqui coloca a lógica para procurar os títulos
                    break
                else:
                    print("A primeira letra tem de vir antes da segunda. Tente novamente")
            else:
                print("As letras desejadas não são letras, por favor selecione uma opção válida")
            
    else:
        while True:
            print("Selecionou: 2-Titulos que começam com a letra x\n")
            letra1=input("Letra inicial do titulo-->")
            letra1=letra1.upper()



def adicionar_carrinho(x):
    if "Vazio" in carro:
        carro.remove("Vazio")

    carro.append(x)
    
    for y in carro:
        print(f"{y}\n")
    
    return carro



def abrir_separar():
    biblioteca=Path(__file__).resolve().parent / "livros.txt"
    livros={}

    #abre o ficheiro e lê cada linha individualmente
    with biblioteca.open("r", encoding="utf-8") as f:

        for num_linha, linha in enumerate(f, start=1):
            linha=linha.strip()

            #ignora linhas vazias caso haja
            if not linha:
                continue

            partes=linha.split(";")

            #salta a primeira linha se for o cabeçalho
            if partes[0].lower() in ("codigo", "código", "isbn"):
                continue

            #separa e atribui uma variável a cada informação dos livros
            codigo=partes[0].strip()
            titulo=partes[1].strip()
            autor=partes[2].strip()
            genero=partes[3].strip()
            preco=float(partes[4].strip())
            quantidade=int(partes[5].strip())

            #guarda os dados do livro no dicionário
            livros[codigo]={
                "linha": num_linha,
                "titulo": titulo,
                "autor": autor,
                "genero": genero,
                "preco": preco,
                "quantidade": quantidade,
            }

    return livros


if __name__=="__main__":
    main()