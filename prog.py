# GRUPO: P13H
import random
import sys
from pathlib import Path
import unicodedata

print("Bem vindo à livraria de terminal\nA qualquer dado momento da experiencia pode optar por ver o seu carrinho escrevendo a letra C no terminal\n")

def main():
<<<<<<< HEAD
    if len(sys.argv)>1:
        biblioteca=Path(sys.argv[1])

    else:
        biblioteca=Path(__file__).resolve().parent/"livros.txt"

    try:
        livros=abrir_separar(biblioteca)

    except FileNotFoundError:
        print(f"Não foi possível encontrar o ficheiro {biblioteca}")
        return

    except ValueError:
        print(f"O ficheiro {biblioteca} não está em UTF-8")
        return

    if not livros:
        print("Não existem livros válidos no ficheiro")
        return

    try:
        promocoes=ler_promocoes()

    except (FileNotFoundError, ValueError):
        print("Não foi possível ler o ficheiro promocoes.txt, não vão ser aplicados descontos\n")
        promocoes={}

    carro={}
=======
    carro=[]
    livros=abrir_separar()
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

    print("Total de livros carregados:", len(livros))
    print()

    while True:
        print(
            "Menu principal(escolha o numero no inicio da opção para a escolher):\n"
            "1-Consultar livros\n"
            "2-Adicionar livros ao carrinho\n"
            "3-Ver carrinho\n"
            "4-Pagar e emitir fatura\n"
            "5-Terminar sessão e guardar stock\n"
            "6-Surpreende-me (pode escrever surpresa)"
        )
        opção=input("Opção escolhida-->").strip()

        if opção=="1":
            search_engine(livros, promocoes, carro)

<<<<<<< HEAD
        elif opção=="2":
            adicionar_carrinho(livros, promocoes, carro)

        elif opção=="3" or opção.lower()=="c":
            ver_carrinho(livros, promocoes, carro)

        elif opção=="4":
            carro=pagar(livros, promocoes, carro)

        elif opção=="5":
            guardar_stock(livros, biblioteca)
            print("Stock guardado, até à próxima")
            break

        elif opção=="6" or opção.lower()=="surpresa":
            surpresa(livros)

        else:
            print("Opção inválida, tente novamente\n")


def search_engine(livros, promocoes, carro):
=======
    search_engine(livros, carro)

def search_engine(livros,carro):
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b
    while True:
        print(
            "Seguintes Opções de filtração(escolha o numero no inicio da opção para a escolher):\n"
            "1-Filtrar Alfabeticamente\n"
            "2-Filtrar por Autor\n"
            "3-Filtrar por genero\n"
            "4-Filtrar por preço\n"
            "5-Filtrar por quantidade\n"
<<<<<<< HEAD
            "6-Ver lista completa"
=======
            "C-Ver carrinho\n"
            "S-Sair"
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b
        )
        opção=input("Opção escolhida-->").strip().lower()
        resultado=None

<<<<<<< HEAD
        if opção not in {"1", "2", "3", "4", "5", "6", "c", "C"}:
            print("Opção inválida, tente novamente")

        else:
            break

    if opção.lower()=="c":
        ver_carrinho(livros, promocoes, carro)

    elif opção=="1":
        filtrar_alfabetiamente(livros, promocoes, carro)

    elif opção=="2":
        filtrar_autor(livros, promocoes, carro)

    elif opção=="3":
        filtrar_genero(livros, promocoes, carro)

    elif opção=="4":
        filtrar_preço(livros, promocoes, carro)

    elif opção=="5":
        filtrar_quantidade(livros, promocoes, carro)

    else:
        mostrar_livros(livros)
=======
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
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

def tirar_acentos(texto):
    #passa para minusculas e tira os acentos para comparar "joao" com "João"
    texto=unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c)!="Mn")


<<<<<<< HEAD
def mostrar_livros(encontrados):
    print(f"\n{'Código':<8}{'Título':<32}{'Autor':<22}{'Género':<15}{'Preço':>8}{'Qtd':>6}")
    print("-"*91)

    for codigo, dados in encontrados.items():
        print(f"{codigo:<8}{dados['titulo'][:30]:<32}{dados['autor'][:20]:<22}{dados['genero'][:13]:<15}{dados['preco']:>7.2f}€{dados['quantidade']:>6}")

    print(f"\n{len(encontrados)} livro(s) encontrado(s)\n")


def filtrar_autor(livros, promocoes, carro):
=======
def filtrar_autor(livros,carro):
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b
    print("Selecionou: 2-Filtrar por Autor\n")

    while True:
        pesquisa=input("Nome do autor ou parte do nome-->").strip()

        #opção de ver o carrinho
        if pesquisa.lower()=="c":
<<<<<<< HEAD
            ver_carrinho(livros, promocoes, carro)
            return
=======
            ver_carrinho(carro)
            continue
                if pesquisa.lower()=="s":
            return "S"
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

        #ignora se nao escreveu nada
        if not pesquisa:
            print("Não escreveu nada, tente novamente")
            continue

        encontrados={}

        #procura os livros cujo autor contem o input escrito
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

def filtrar_genero(livros, promocoes, carro):
    print("Selecionou: 3-Filtrar por genero\n")

    #lista dos generos diferentes que existem no ficheiro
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
<<<<<<< HEAD
            ver_carrinho(livros, promocoes, carro)
            return
=======
            ver_carrinho(carro)
            continue
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

        #repete se o input n for válido
        if not pesquisa:
            print("Não escreveu nada, tente novamente\n")
            continue
                if pesquisa.lower()=="s":
            return "S"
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

def filtrar_preço(livros, promocoes, carro):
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
<<<<<<< HEAD
            ver_carrinho(livros, promocoes, carro)
            return
=======
            ver_carrinho(carro)
            continue
        if limite1.lower()=="s":
            return "S"
        
            
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

        limite2=input("Preço maximo-->").strip().replace(",", ".")

        if limite2.lower()=="c":
<<<<<<< HEAD
            ver_carrinho(livros, promocoes, carro)
            return
=======
            ver_carrinho(carro)
            continue
        if limite2.lower()=="s":
            return "S"
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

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

<<<<<<< HEAD
def filtrar_quantidade(livros, promocoes, carro):
    print("Selecionou: 5-Filtrar por quantidade\n")

    #quantidade minima e maxima que existem no ficheiro
    quant_min=min(dados["quantidade"] for dados in livros.values())
    quant_max=max(dados["quantidade"] for dados in livros.values())

    print(f"As quantidades vao de {quant_min} a {quant_max}")
=======
    #quantidade minima e maxima que existem no ficheiro
    qtd_min=min(dados["quantidade"] for dados in livros.values())
    qtd_max=max(dados["quantidade"] for dados in livros.values())

    print(f"As quantidades vao de {qtd_min} a {qtd_max}")
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b
    print("Pode deixar um dos limites vazio (carregue so no Enter) para nao o usar\n")

    while True:
        limite1=input("Quantidade minima-->").strip()

<<<<<<< HEAD
        #opção de ver o carrinho
        if limite1.lower()=="c":
            ver_carrinho(livros, promocoes, carro)
            return
=======
        #opções de carrinho e sair
        if limite1.lower()=="c":
            ver_carrinho(carro)
            continue

        if limite1.lower()=="s":
            return "S"
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

        limite2=input("Quantidade maxima-->").strip()

        if limite2.lower()=="c":
<<<<<<< HEAD
            ver_carrinho(livros, promocoes, carro)
            return
=======
            ver_carrinho(carro)
            continue

        if limite2.lower()=="s":
            return "S"
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

        #ignora se nao escreveu nada nos dois
        if not limite1 and not limite2:
            print("Não escreveu nada, tente novamente\n")
            continue

        #converte os limites para numeros
        try:
<<<<<<< HEAD
            minimo=int(limite1) if limite1 else quant_min
            maximo=int(limite2) if limite2 else quant_max

=======
            minimo=int(limite1) if limite1 else qtd_min
            maximo=int(limite2) if limite2 else qtd_max
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b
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
<<<<<<< HEAD
            print(f"Nenhum livro encontrado entre {minimo} e {maximo}, tente novamente\n")
            continue

        mostrar_livros(encontrados)
        return encontrados

def filtrar_alfabetiamente(livros, promocoes, carro):
    filtrados={}
    alfabeto=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
=======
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
>>>>>>> 85a910a5d12ad2fa076971e8de154160268c738b

    while True:
        print("Selecionou: 1-Filtrar Alfabeticamente\nDe entre este filtro tem as seguintes opções(todo o x e y é exemplo de letra):")
        print("1-Titulos da letra x à y\n2-Titulos que começam com a letra x")

        opção=input("Opção escolhida-->")

        if opção not in {"1", "2", "c", "C"}:
            print("Opção inválida, tente novamente")

        else:
            break

    if opção.lower()=="c":
        ver_carrinho(livros, promocoes, carro)
        return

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
                    for codigo, dados in livros.items():
                        titulo=tirar_acentos(dados["titulo"])

                        if titulo and titulo[0] in letras_validas:
                            filtrados[codigo]=dados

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
                for codigo, dados in livros.items():
                    titulo=tirar_acentos(dados["titulo"])

                    if titulo and titulo[0]==letra1:
                        filtrados[codigo]=dados

                break

            else:
                print("Escreva uma letra válida")

    if len(filtrados)==0:
        print("Nenhum resultado encontrado\n")

    else:
        mostrar_livros(filtrados)

    return filtrados



def surpresa(livros):
    #escolhe so entre os livros que ainda tem stock
    disponiveis=[]

    for codigo, dados in livros.items():
        if dados["quantidade"]>0:
            disponiveis.append(codigo)

    if not disponiveis:
        print("Não há livros em stock para a surpresa\n")
        return

    codigo=random.choice(disponiveis)

    print("A sua surpresa é...")
    mostrar_livros({codigo: livros[codigo]})
    print(f"Se gostar, adicione-o ao carrinho com o código {codigo}\n")


def adicionar_carrinho(livros, promocoes, carro):
    print("Selecionou: 2-Adicionar livros ao carrinho\n")

    while True:
        codigo=input("Código do livro(exemplo L001)-->").strip()

        #opção de ver o carrinho
        if codigo.lower()=="c":
            ver_carrinho(livros, promocoes, carro)
            return

        #verifica se o livro existe
        if codigo not in livros:
            print(f"Não existe nenhum livro com o código '{codigo}', tente novamente\n")
            continue

        break

    print(f"Livro escolhido: {livros[codigo]['titulo']} ({livros[codigo]['quantidade']} em stock)")

    while True:
        quantidade=input("Quantidade-->").strip()

        if quantidade.lower()=="c":
            ver_carrinho(livros, promocoes, carro)
            return

        #converte a quantidade para numero
        try:
            quantidade=int(quantidade)

        except ValueError:
            print("A quantidade tem de ser um numero inteiro, tente novamente\n")
            continue

        if quantidade<=0:
            print("A quantidade tem de ser maior que zero, tente novamente\n")
            continue

        #soma o que ja estava no carrinho para nao passar o stock
        total=carro.get(codigo, 0)+quantidade

        if total>livros[codigo]["quantidade"]:
            print(f"Stock insuficiente, existem {livros[codigo]['quantidade']} e já tem {carro.get(codigo, 0)} no carrinho, tente novamente\n")
            continue

        carro[codigo]=total
        print(f"Adicionado ao carrinho: {quantidade}x {livros[codigo]['titulo']}\n")
        return carro


def ver_carrinho(livros, promocoes, carro):
    if not carro:
        print("O carrinho está vazio\n")
        return

    total=0

    print(f"\n{'Título':<32}{'Qtd':>5}{'Preço':>9}{'Desc.':>8}{'Total':>10}")
    print("-"*64)

    for codigo, quantidade in carro.items():
        dados=livros[codigo]

        #desconto do genero do livro, se nao houver é 0
        desconto=promocoes.get(dados["genero"], 0)
        linha=round(dados["preco"]*quantidade*(1-desconto/100), 2)
        total+=linha

        print(f"{dados['titulo'][:30]:<32}{quantidade:>5}{dados['preco']:>8.2f}€{desconto:>7g}%{linha:>9.2f}€")

    print(f"\nTotal a pagar: {total:.2f}€\n")


def pagar(livros, promocoes, carro):
    if not carro:
        print("O carrinho está vazio, não há nada para pagar\n")
        return carro

    #lista dos generos que estao no carrinho, sem repetir
    generos=[]

    for codigo in carro:
        if livros[codigo]["genero"] not in generos:
            generos.append(livros[codigo]["genero"])

    generos.sort()

    total=0
    sem_desconto=0

    print("\n" + "FATURA".center(82))
    print(f"\n{'Título':<28}{'Autor':<22}{'Qtd':>5}{'Preço':>9}{'Desc.':>8}{'Total':>10}")
    print("-"*82)

    for genero in generos:
        print(f"\n{genero}")

        for codigo, quantidade in carro.items():
            dados=livros[codigo]

            if dados["genero"]==genero:
                desconto=promocoes.get(genero, 0)
                linha=round(dados["preco"]*quantidade*(1-desconto/100), 2)
                total+=linha
                sem_desconto+=round(dados["preco"]*quantidade, 2)

                print(f"{dados['titulo'][:26]:<28}{dados['autor'][:20]:<22}{quantidade:>5}{dados['preco']:>8.2f}€{desconto:>7g}%{linha:>9.2f}€")

    print("-"*82)
    print(f"{'Total sem desconto:':<60}{sem_desconto:>21.2f}€")
    print(f"{'Descontos:':<60}{sem_desconto-total:>21.2f}€")
    print(f"{'Total pago:':<60}{total:>21.2f}€\n")

    #atualiza o stock com o que foi comprado
    for codigo, quantidade in carro.items():
        livros[codigo]["quantidade"]-=quantidade

    print("Compra finalizada, obrigado pela preferência\n")

    #devolve o carrinho vazio
    return {}


def guardar_stock(livros, biblioteca):
    with biblioteca.open("w", encoding="utf-8") as f:
        f.write("codigo;titulo;autor;genero;preco;stock\n")

        for codigo, dados in livros.items():
            f.write(f"{codigo};{dados['titulo']};{dados['autor']};{dados['genero']};{dados['preco']:.2f};{dados['quantidade']}\n")


def ler_promocoes():
    ficheiro=Path(__file__).resolve().parent / "promocoes.txt"
    promocoes={}

    with ficheiro.open("r", encoding="utf-8") as f:

        for num_linha, linha in enumerate(f, start=1):
            linha=linha.strip()

            #ignora linhas vazias caso haja
            if not linha:
                continue

            partes=linha.split(";")

            #salta a primeira linha se for o cabeçalho
            if partes[0].lower() in ("genero", "género"):
                continue

            if len(partes)<2:
                print(f"Linha {num_linha} de promocoes.txt ignorada, faltam campos")
                continue

            try:
                desconto=float(partes[1].strip().replace(",", "."))

            except ValueError:
                print(f"Linha {num_linha} de promocoes.txt ignorada, desconto inválido")
                continue

            if desconto<0 or desconto>100:
                print(f"Linha {num_linha} de promocoes.txt ignorada, desconto fora de 0 a 100")
                continue

            promocoes[partes[0].strip()]=desconto

    return promocoes


def abrir_separar(biblioteca):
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

            #salta as linhas que nao tem todos os campos
            if len(partes)<6:
                print(f"Linha {num_linha} ignorada, faltam campos")
                continue

            #separa e atribui uma variável a cada informação dos livros
            codigo=partes[0].strip()
            titulo=partes[1].strip()
            autor=partes[2].strip()
            genero=partes[3].strip()

            try:
                preco=float(partes[4].strip().replace(",", "."))
                quantidade=int(partes[5].strip())

            except ValueError:
                print(f"Linha {num_linha} ignorada, preço ou quantidade inválidos")
                continue

            if preco<0 or quantidade<0:
                print(f"Linha {num_linha} ignorada, preço ou quantidade negativos")
                continue

            if codigo in livros:
                print(f"Linha {num_linha} ignorada, o código {codigo} já existe")
                continue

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
