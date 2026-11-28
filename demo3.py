# GRUPO: P13H
import random
import sys
from pathlib import Path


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
    print(
        "Seguintes Opções de filtração(escolha o numero no inicio da opção para a escolher):\n"
        "1-Filtrar Alfabeticamente\n"
        "2-Filtrar por Autor\n"
        "3-Filtrar por genero\n"
        "4-Filtrar por preço\n"
        "5-Filtrar por quantidade"
    )
    print()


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