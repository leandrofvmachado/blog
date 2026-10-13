chamada | prefix atual | len(prefix) == n? | o que faz
1       | ""            | não (0 != 2)      | ...

00,01,10,11
1, "", não, instanciar dois novos nós(0 e 1)
2, "0", não(1!=2), instanciar dois novos nós(0 e 1)
3, "00", sim, append em resultados e termina a recursão para esse lado
4, "01", sim, append em resultados  e termina a recursão para esse lado
5, "1", não, instanciar dois novos nós
6 "10", sim, append em resultados  e termina a recursão para esse lado
7, "11", sim, append em resultados  e termina a recursão para esse lado

condição de parada
len(node) == len(nums)

