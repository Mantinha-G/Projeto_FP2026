# GRUPO: P13H
import random
import sys
from pathlib import Path
import unicodedata

print("Bem vindo à livraria de tterminal\nA qualquer e dado momento da experiencia pode optar por ver o seu carrinho escrevendo a letra C no terminal\n")

def main():
    livros=abrir_separar()

    print("Total de livros carregados:", len(livros))
    print()

    for x in range(1, 51):
        codigo=f"L{x:03d}"

        if codigo in livros:
            print(f"Exemplo {codigo}:", livros[codigo])
            print()

    search_engine(livros)


def search_engine(livros):
    carro=["Vazio"]
    while True:
        print(
            "Seguintes Opções de filtração(escolha o numero no inicio da opção para a escolher):\n"
            "1-Filtrar Alfabeticamente\n"
            "2-Filtrar por Autor\n"
            "3-Filtrar por genero\n"
            "4-Filtrar por preço\n"
            "5-Filtrar por quantidade"
        )
        opção=input("Opção escolhida-->")

        if opção not in {"1", "2", "3", "4", "5", "c", "C"}:
            print("Opção inválida, tente novamente")
        else:
            break
    
    if opção.lower()=="c":
        adicionar_carrinho("Vazio", carro)

    elif opção=="1":
        filtrar_alfabetiamente()

    elif opção=="2":
        filtrar_autor(livros)
    
    elif opção=="3":
        filtrar_genero(livros)
    
    elif opção=="4":
        filtrar_preço(livros)

    else:
        filtrar_quantidade()

def tirar_acentos(texto):
    #passa para minusculas e tira os acentos para comparar "joao" com "João"
    texto=unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c)!="Mn")


def filtrar_autor(livros):
    print("Selecionou: 2-Filtrar por Autor\n")

    while True:
        pesquisa=input("Nome do autor ou parte do nome-->").strip()

        #opção de ver o carrinho
        if pesquisa.lower()=="c":
            adicionar_carrinho("Vazio", carro)
            return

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
        return encontrados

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
            adicionar_carrinho("Vazio", carro)
            return

        #ignora se nao escreveu nada
        if not pesquisa:
            print("Não escreveu nada, tente novamente\n")
            continue

        encontrados={}

        #procura os livros que o genero contem o texto escrito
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
            adicionar_carrinho("Vazio", carro)
            return

        limite2=input("Preço maximo-->").strip().replace(",", ".")

        if limite2.lower()=="c":
            adicionar_carrinho("Vazio", carro)
            return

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

def filtrar_alfabetiamente():
    filtrados={}
    alfabeto=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

    while True:
        print("Selecionou: 1-Filtrar Alfabeticamente\nDe entre este filtro tem as seguintes opções(todo o x e y é exemplo de letra):")
        print("1-Titulos da letra x à y\n2-Titulos que começam com a letra x")

        opção=input("Opção escolhida-->")
        
        if opção not in {"1", "2", "c", "C"}:
            print("Opção inválida, tente novamente")
        else:
            break

    if opção.lower()=="c":
        adicionar_carrinho("Vazio", carro)

    elif opção=="1":
        while True:
            print("Selecionou: 1-Titulos da letra x à y\n")
            letra1=input("Letra do inicio do limite-->").lower()
            letra2=input("Letra do fim do limite-->").lower()
        
            #verificar se ambas estão no alfabeto
            if letra1 in alfabeto and letra2 in alfabeto:
                print(f"A filtrar entre {letra1} e {letra2}...")
                
                id1=alfabeto.index(letra1)
                id2=alfabeto.index(letra2)
                
                #garantir que a ordem está correta
                if id1<=id2:
                    letras_validas=alfabeto[id1:id2+1]
                    #lógica aplicada para a opção 1
                    for letra in letras_validas:
                        titulo=dados.get('titulo', '')[:30]
                        primeira_letra=titulo[0].lower()
                        if primeira_letra == letra1:
                            filtrados[codigo]=titulo
                    break
                else:
                    print("A primeira letra tem de vir antes da segunda. Tente novamente")
            else:
                print("As letras desejadas não são letras, por favor selecione uma opção válida")
            
    else:
        while True:
            print("Selecionou: 2-Titulos que começam com a letra x\n")
            letra1=input("Letra inicial do titulo-->").lower()

            if letra1 in alfabeto:
                for codigo, dados in encontrados.items():
                    titulo=dados.get('titulo', '')[:30]
                    if titulo and titulo[0].lower()==letra1:
                        filtrados[codigo]=titulo
                break

            else:
                print("Escreva uma letra válida")
    
    if len(filtrados)==0:
        return "Nenhum resultado encontrado"
    
    else:
        return filtrados



def adicionar_carrinho(x, carro):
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