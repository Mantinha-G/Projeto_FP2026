# GRUPO: P13H
import random
import sys
from pathlib import Path

print("Bem vindo à livraria de tterminal\nA qualquer e dado momento da experiencia pode optar por ver o seu carrinho escrevendo a letra C no terminal\n")

def main():
    carro=["Vazio"]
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
        adicionar_carrinho("Vazio")

    elif opção=="1":
        filtrar_alfabetiamente()

    elif opção=="2":
        filtrar_autor()
    
    elif opção=="3":
        filtrar_genero()
    
    elif opção=="4":
        filtrar_preço()

    else:
        filtrar_quantidade()


def filtrar_alfabetiamente():
    #Exemplo de alfabeto (caso precise de definir)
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