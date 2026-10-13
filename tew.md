1.  Contar ocorrências de cada elemento de uma lista, em uma linha
	1. for num in nums: frequency[ num ] += 1
2.  Dado d = {"a":3,"b":1}, iterar sobre pares chave/valor
	1. for key, value in a.items():
3.  Ordenar palavras por frequência DECRESCENTE, empate em ordem alfabética
	1. sorted(array, k = par, par:(-freq, ordem))
4.  Ler d[k] com default 0 se a chave não existe
	1. a = d.get(k, 0)
5.  Inicializar "melhor resposta ainda não encontrada" para um mínimo
	1. answer = 10000000
6.  Últimos 3 elementos de uma lista; os 3 primeiros; tudo menos o último
	1. list[3:], list[:3], ???
7.  Percorrer índice e valor ao mesmo tempo
	1. for i, num in enumerate(nums)
8.  Esqueleto de two pointers: inicialização + condição do while
	1. left =0, right = len(nums)-1, while left < right
9.  Cálculo do mid em binary search (as duas formas)
	1. ???
10. Remover o bit 1 mais à direita de x
	1. ???
11. Checar se x é ímpar usando bit
	1. ???
12. Empilhar tupla e desempilhar lendo os dois campos
	1. stack.append((a,b)); (a,b) = stack.pop()
13. Fila: criar, adicionar no fim, tirar do início
14. 