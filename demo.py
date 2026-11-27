# GRUPO: P13H
import random
import sys
from pathlib import Path


def main():
    biblioteca=Path(__file__).resolve().parent / "livros.txt"
    livros={}

    #abre o ficheiro e lê cad linha individualmente
    with biblioteca.open("r", encoding="utf-8") as f:

        for num_linha, linha in enumerate(f, start=1):
            linha=linha.strip()

            #ignora linhas vazias cajo haja
            if not linha:
                continue

            partes=linha.split(";")

            #salta a primeira linha se for o cabeçalho
            if partes[0].lower() in ("codigo", "código", "isbn"):
                continue

            #separa e atribui uma variavel a cada informação dos livros
            codigo=partes[0].strip()
            titulo=partes[1].strip()
            autor=partes[2].strip()
            genero=partes[3].strip()
            preco=float(partes[4].strip())
            quantidade=int(partes[5].strip())

            #guarda os dados do livro associados ao seu código
            livros[codigo]={
                "linha": num_linha,
                "titulo": titulo,
                "autor": autor,
                "genero": genero,
                "preco": preco,
                "quantidade": quantidade,
            }

    print("Total de livros carregados:", len(livros))
    for x in range(0,50):
        print(f"Exemplo L0{x}:", livros.get(f"L0{x}"))
        print()#puramente estetico para dar um paragrafo apos cada print



if __name__=="__main__":
    main()