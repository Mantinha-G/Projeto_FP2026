# README - Informações sobre o trabalho

Informações de leitura deste README:

Todo o texto entre "" são comando para o terminal e --> indica a ordem de 
comandos e --> é equivalente a uma nova linha no terminal(enter e depois inserir
novo comando).


GRUPO: P13H


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

Instalar Python3 no terminal.

Como o programa usa módulos que já vêm com o Python (sys, pathlib e unicodedata), 
a instalação do python é suficiente.

Os ficheiros prog.py, livros.txt e promocoes.txt devem estar na mesma pasta.


Instruções:

Verificar se já está instalado - "python3 --version"


Caso nao esteja:

em Ubunto/Windows - "sudo apt update" --> "sudo apt install python"

em macOS - "brew install python3"


Caso esteja:
Seguir para o proximo tópico.


## Executar o programa

Requisitos:
python3 instalado
livros.txt promocoes.txt e prog.py devem estar na mesma pasta

Inserir os seguintes comandos no terminal:
"cd ~/(inserir caminho para a pasta onde se encontram os ficheiro)" --> "python3 prog.py"


Para usar outro ficheiro de livros com o mesmo formato (o ficheiro é passado
como argumento na linha de comandos):

python3 prog.py outro_ficheiro.txt

O ficheiro promocoes.txt é sempre lido da pasta do programa.(se quiser utilizar um novo 
ficheiro terá que alterar o codigo ou substituir o antigo ficheiro por um com o mesmo nome).

Ao abrir aparece o menu principal, é só escolher o numero da opção:
1-Consultar livros (abre outro menu com os filtros e a lista completa)
2-Adicionar livros ao carrinho
3-Ver carrinho
4-Pagar e emitir fatura
5-Terminar e guardar stock
6-Surpreende-me (também funciona escrevendo a palavra surpresa)

Em qualquer momento pode escrever a letra C (ou c) para ver o carrinho.
Só não funciona nas letras do filtro alfabetico, porque aí o c é uma letra
como as outras.(recomendação é escolher uma ou duas letras aleatoriamente aleatoriamente 
conforme a opção e posteriormente escrever "c" ou "C" para ver o carrinho).


## Funcionalidades base pedidas

Ler a base de dados de livros: presente. Le o livros.txt como argumento. 
Linhas vazias ou mal feitas (faltam campos, preço ou quantidade
inválidos, códigos repetidos) são ignoradas com um aviso. Se o ficheiro não
existir ou não tiver livros validos o programa avisa e termina.

Consultar livros disponíveis: presente. Dá para ver a lista completa ou filtrar
por ordem alfabetica (de uma letra a outra, ou so uma letra), por autor, por
genero, por preço e por quantidade em stock. Nos filtros de autor e genero basta
escrever parte do nome e nao é preciso acertar nos acentos nem nas maiusculas.
Nos de preço e quantidade pode-se deixar um dos limites vazio.

Adicionar livros ao carrinho: presente. Pede o código e a quantidade e verifica
se o código existe, se a quantidade é um inteiro maior que zero e se a
quantidade total (contando com o que já esta no carrinho) nao passa o stock.
Pode ser usada as vezes que quiser.

Consultar o carrinho a quase qualquer momento: presente. Mostra o titulo, quantidade, 
preço, desconto e total de cada livro e o total a pagar.(fora no filtro alfabetico mas 
pode ser facilmente concertado)

Aplicar descontos por categoria: presente. Os descontos vem do promocoes.txt e
são aplicados sempre que se calculam totais (carrinho e fatura). Os generos que
nao estao no ficheiro ficam sem desconto.

Pagar e emitir fatura: presente. A fatura mostra os livros organizados por
genero, com titulo, autor, quantidade, preço, desconto e total, e no fim o total
sem desconto, o valor descontado e o total pago. Depois de pagar o stock é
atualizado e o carrinho fica vazio.

Terminar e guardar o stock: presente. Ao escolher a opção 5 o stock atualizado
é gravado no mesmo ficheiro de livros que foi lido, com o mesmo formato.
Atenção que as linhas ignoradas ao ler o ficheiro (por estarem mal feitas) nao
são gravadas.

Interface e robustez: inputs inválidos, campos vazios e ficheiros com problemas
são tratados com mensagens e voltam a pedir o valor.


## Funcionalidades extra

- Pesquisa por autor e genero sem diferenciar acentos e maiusculas
  (por exemplo "jose" encontra "José Saramago"). Tivemos em atenção a este ponto 
  devido à facilidade de erros na escrita (facilitando a simplicidade do uso para 
  o "cliente" ou usuário)
- Os precos podem ser escritos com virgula ou ponto.(algo simples diminuindo 
  inputs inválidos)
- Filtros por intervalo de preço e de quantidade com limites opcionais.
- Fatura organizada por genero literario.(por questões de organização preferencial)
- Surpreende-me: no menu principal, quem escrever 6 ou a palavra "surpresa"
  recebe um livro escolhido ao acaso (só entre os que ainda estão disponiveis em stock) e o
  codigo para o poder adicionar ao carrinho.


## Casos de teste

- Opção 2 com um código que nao existe (ex: L823) e com letras em vez de numeros.
- Opção 2 com quantidade 0, negativa, 2.5 ou texto.
- Adicionar L001 (stock 8) com quantidade 5 e novamente o mesmo livro com um numero
  inicialmente válido, deveria recusar porque passa o stock.
- Adicionar o mesmo livro duas vezes e ver no carrinho se as quantidades somam.
- Escrever C no carrinho vazio, deve dizer que está vazio.
- Pagar com o carrinho vazio, deve avisar que está vazio e nao fazer nada.
- Comprar livros de generos diferentes (ex: L001 Romance, L009 Ciência e
  L003 Informática) e ver os descontos de 10%, 12% e 0% na fatura.
- Depois de pagar, voltar a consultar o livro e ver se o stock desceu.
- Filtrar por autor "saramago", "JOSE" e "xyz" (sem resultados).
- Filtro de preço com só o minimo, só o maximo, com minimo maior que o maximo
  e com texto.
- Filtro alfabetico de "a" a "c", de "c" a "a" e so a letra "o".(recomendável testar 
  outras letras aleatoriamente)
- Escolher uma opção do menu que nao existe.
- Escrever surpresa (SURPRESA ou 6) no menu principal varias vezes e ver
  se o livro muda. Depois comprar todo o stock de um livro e ver se esse
  livro deixa de poder sair.
- Opção 5 e voltar a abrir o programa para ver se o stock ficou guardado.
- Correr com um ficheiro que nao existe: python3 prog.py nada.txt
- Correr com um ficheiro com o mesmo nome mas com linahs diferentes e averiguar 
  se realmente lê o novo ficheiro corretamente.
- Correr com um ficheiro com linhas mal feitas (campos a menos, preço com
  texto) para ver os avisos.

  "Loophole" encontrado:
- Correr um ficheiro onde os argumentos estão por ordem errada (devido à forma 
como a analise foi desenvolvida desde que o preço e a quantidade continuem a ser 
numeros a linha é lida, no entanto se nos campos em que se espera texto apenas 
constar alguns elementos textuais e nas linhas que se espera elementos que podem 
ser convertidos para numericos realmente existires esses elementos, sendo quantidade 
inteiro e preço não a leitura será feita e os valores serão atribuidos incorretamente 
devido à ordem; por exemplo José Saramago ficar atribuido ao titulo ao invés de autor).

Os seguintes erros foram encontrados utilizando a assistência da seguinta IA - https://claude.ai:
 
Prompt utilizado:
"Loophole" encontrado:
- Correr um ficheiro onde os argumentos estão por ordem errada (devido à forma 
como a analise foi desenvolvida desde que o preço e a quantidade continuem a ser 
numeros a linha é lida, no entanto se nos campos em que se espera texto apenas 
constar alguns elementos textuais e nas linhas que se espera elementos que podem 
ser convertidos para numericos realmente existires esses elementos, sendo quantidade 
inteiro e preço não a leitura será feita e os valores serão atribuidos incorretamente 
devido à ordem; por exemplo José Saramago ficar atribuido ao titulo ao invés de autor).
encontra mais erros assim

Resultado:
Vou procurar mais casos destes a sério, testando numa cópia em vez de só ler o código.

Reparei que alguns testes apontaram para a cópia em uploads, e o programa grava ao sair. 
Vou confirmar que o teu livros.txt ficou intacto.

Encontrei vários, e testei quase todos. Só um foi deduzido do código (o 11). 
Corri tudo em cópias, por isso o teu livros.txt não foi alterado (confirmei que ficou 
igual ao original).

Mais importantes:
1. nan e inf como preço ou desconto são aceites. O teste preco<0 não os apanha. 
Resultado: a tabela mostra nan€ e, com Romance;nan no promocoes.txt, o total a 
pagar fica nan€.
2. Código vazio é aceite (linha ;Título;Autor;...). Depois compra-se esse livro 
carregando só em Enter no código.
3. Linhas com mais de 6 campos são aceites sem aviso. Os campos a mais são descartados 
e perdem-se ao guardar.
4. python3 prog.py /alguma/pasta dá erro feio (IsADirectoryError), porque só tratas 
FileNotFoundError.
5. Ctrl+D (fim de entrada) no menu dá erro feio e o stock não é guardado. Ctrl+C acaba 
da mesma forma.
6. Género das promoções com maiúsculas ou acentos diferentes dá desconto 0 sem avisar. 
Com romance;50 no promocoes.txt, "Os Maias" ficou a 0%.

Mais pequenos:
7. Títulos que começam com número (o "1984") nunca saem no filtro alfabético: de a a z 
aparecem 49 livros em 50. Só aparecem na lista completa.
8. Preço com mais de 2 casas é arredondado ao guardar: 14.999 ficou 15.00 no ficheiro.
9. 1_0 é aceite como quantidade 10 (o Python aceita underscores em números). Também 1e3 
como preço.
10. Ficheiro com BOM (típico do Bloco de Notas): o cabeçalho não é reconhecido e dá o 
aviso "Linha 1 ignorada...". É inofensivo, mas confunde, e o BOM desaparece ao guardar.
11. Não dá para pesquisar só por "c" em autor ou género, porque é interpretado como carrinho. (Deduzido do código; o teste N só confirmou que mostra o carrinho.)
12. Gravar pode falhar (ficheiro só de leitura, disco cheio) e dar erro no fim, perdendo 
a sessão. Não teste

Como estes resultados foram obtidos utilizando IA não foram corrigidos nenhum destes 
casos sendo que podem ser confirmados testando o programa