# pythonTR1 
Jogo de Adivinhação de Números
Descrição do Projeto

Este é um jogo interativo em Python onde o usuário tenta adivinhar um número secreto gerado aleatoriamente entre 1 e 100. O jogador tem até 10 tentativas para acertar o número. Após cada palpite, o programa dá uma dica indicando se o número secreto é maior ou menor que o palpite. O jogo termina quando o usuário acerta o número ou esgota as tentativas.

Como usar

Certifique-se de ter Python instalado na sua máquina (versão 3.x).

Salve o arquivo do programa com o nome jogo_adivinhacao.py.

Execute o programa no terminal ou prompt de comando:

python jogo_adivinhacao.py


Siga as instruções na tela para digitar seus palpites.

Estruturas utilizadas

Loop while: utilizado para controlar o número de tentativas do jogador (máximo de 10). Ele repete a solicitação de palpites até que o usuário acerte o número ou esgote as tentativas.

Estruturas de controle de fluxo:

break: para sair do loop quando o usuário acerta o número.

continue: usado para ignorar entradas inválidas (como vazias, não numéricas ou fora do intervalo), fazendo o programa pedir novamente a entrada sem contar como tentativa.

Entrada de dados e validação:

O programa usa input() para capturar o palpite do usuário.

Valida se a entrada não está vazia.

Verifica se o valor é numérico (apenas dígitos).

Garante que o número está no intervalo de 1 a 100.

Se alguma validação falhar, o programa avisa o usuário e pede a entrada novamente sem contar a tentativa.

Condicionais if, elif e else:

Para validar o valor do palpite.

Para comparar o palpite com o número secreto e dar dicas (“tente um número maior” ou “tente um número menor”).

Para controlar o fluxo do jogo e informar o resultado final.

Estrutura do programa:

Começa com uma mensagem de boas-vindas e explicação.

Meio: repetição das tentativas com validação e dicas.

Fim: mensagem de vitória ou derrota e agradecimento.