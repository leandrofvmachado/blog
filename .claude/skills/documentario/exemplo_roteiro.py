# Exemplo real: o filme do Bitcoin (dez 2026). As mídias dele ficam em html/media/btc/.
TITULO = 'A IA vai quebrar o Bitcoin'; MIDIA = 'btc'
_T = ROOT + '/tools/voiceover/out/btc-2026/'
TRILHA = [(_T + 'p1.mp3', 0), (_T + 'p2.mp3', 'Dezembro'), (_T + 'p3.mp3', 'E se quebrar?'), (_T + 'p1.mp3', 'A IA do outro lado')]
DIGA = [('Bitcoin Core', 'Bitcóin Cór'), ('Bitcoins', 'Bitcóins'), ('bitcoins', 'bitcóins'), ('Bitcoin', 'Bitcóin'), ('bitcoin', 'bitcóin'), ('Satoshi', 'Satôchi'), ('Coldcard', 'Côuldi Card'),
        ('Red Team', 'Réd Tím'), ('NSA', 'ene ésse á'), ('Lil Pump', 'Líu Pâmp'), ('Clavicular', 'Claviquiular'), ('Tim Ruffing', 'Tím Rúfing'), ('Pieter Wuille', 'Píter Víla'), ('Adam Back', 'Édam Bék'),
        ('Waystone', 'Uêistoun'), ('New York Times', 'Níu Iórk Táims'), ('WhatsApp', 'Uótsap'), ('Mark Chen', 'Mark Tchén'), ('Michael Saylor', 'Máicou Sêilor'), ('streamer', 'istrímer')]
_P = [tuple(p[:2]) for p in json.load(open(_T + 'preco.json'))]; _H = [p[2] for p in json.load(open(_T + 'preco.json'))]
_i = lambda h: _H.index('2026-12-' + h)
_min = min((i for i, h in enumerate(_H) if h < '2026-12-06'), key=lambda i: _P[i][1])
YT = 'YouTube, CC BY'

# --- abertura
sl(frame(vid('mina2', out=1), pic('moeda', 1, 2), pag('pg_joint', 2)),
   'A inteligência artificial vai quebrar o Bitcoin?',
   'Em dezembro, o mercado achou que sim. O preço caiu trinta por cento em três dias.',
   'No fim deste vídeo, você vai saber o que a inteligência artificial achou de verdade, o que aconteceria se ela quebrasse, e por que ela também virou a defesa.', src=f'Compass Mining ({YT}) · Wikimedia Commons · Anthropic')
titulo('A IA vai quebrar o Bitcoin?', 'agosto a dezembro de 2026', 'Vamos começar pelo que protege um bitcoin.')

# --- o que protege
divisor('O que protege um bitcoin', 'O que protege um bitcoin.')
sl(frame(vid('email', out=1), pag('pg_wp', 1)), 'Em outubro de 2008, alguém que assinava Satoshi Nakamoto mandou um e-mail para uma lista de criptógrafos.',
   'A ideia: um dinheiro que não precisa de banco. Ninguém sabe até hoje quem é Satoshi.', src=f'ReasonTV ({YT}) · bitcoin.org')
sl(frame(vid('pizza', out=1), vid('loja2', 1, 2), vid('atm', 2)), 'Em 2010, dez mil bitcoins compraram duas pizzas.', 'Hoje ele paga até a lavanderia, na Suíça.', 'E sai de caixa eletrônico.', src=f'Blockchain State, Cointelegraph e General Bytes ({YT})')
sl(frame(vid('mina1', out=1), vid('mina4', 1, 2), pic('vault', 2)), 'Galpões como este, no mundo inteiro, registram cada transação.', 'Só que não são eles que guardam o seu dinheiro.',
   'O que guarda é uma chave: um número secreto, de até setenta e oito dígitos. Quem tem o número, tem as moedas.', src=f'Compass Mining ({YT}) · Wikimedia Commons, domínio público')
sl(frame(pic('ledger', out=2), leg('Chave privada → chave pública', 'fácil de ir, impossível de voltar', 1, 2), vid('mina3', 2)), 'Dessa chave secreta sai uma chave pública, que a rede inteira pode ver.',
   'Ir de uma para a outra é fácil. Voltar, ninguém nunca conseguiu.', 'É uma conta em cima de uma curva elíptica. Se alguém achar o caminho de volta, abre qualquer cofre.', src=f'Wikimedia Commons (CC BY-SA 2.0) · Compass Mining ({YT})')

# --- agosto
divisor('Agosto', 'Agosto. O ensaio.')
post('cprkrn', '@cprkrn, 13 mai 2026', 'Antes, uma história de maio. Um homem perdeu a senha da carteira dele por onze anos. Cinco bitcoins, uns quatrocentos mil dólares.',
     'Ele jogou os arquivos do computador velho no Claude. E o Claude achou.', 'Repara: a IA não quebrou a matemática. Ela achou um arquivo esquecido, que abria com uma frase anotada num caderno.',
     txt=[('"O CLAUDE ACABOU DE QUEBRAR ISSO. VOU DAR O SEU NOME AO MEU FILHO."', 1, 2), ('Um arquivo antigo da carteira, no computador da faculdade.', 2)], z={'1': [1.2, 50, 45]}, extra=' · Decrypt')
sl(frame(vid('trezor', out=1), pag('pg_cold', 1, 0, {'1': [1.3, 50, 30], '2': [1.6, 50, 45]})), 'Dois meses depois, a história é outra. Aparece um defeito na Coldcard, uma carteira física famosa por ser segura.',
   'Um erro de 2021 fazia a chave sair de um sorteio previsível. Dava para adivinhar.', 'Em poucos dias, sumiram mais de mil e trezentos bitcoins. Uns oitenta e oito milhões de dólares.', src=f'Trezor ({YT}) · Blockhead, 3 ago 2026')
post('coldrob', '@Rob1Ham, 3 ago 2026', 'A fabricante suspeita que o ladrão usou uma ferramenta automática para vasculhar o código antigo.', 'E o aviso que correu foi este: vocês ainda têm tempo, tirem o dinheiro daí.',
     txt=[('"VOCÊ AINDA TEM TEMPO. TIRE O SEU..."', 1)], z={'1': [1.2, 50, 60]})
sl(frame(pag('pg_red', 0, 0, {'1': [1.5, 5, 35]})), 'Aí um grupo de voluntários decide fazer a mesma coisa, só que antes do próximo ladrão.', 'O nome: Bitcoin Red Team.', src='Bitcoin News, 6 ago 2026')
post('rob', '@Rob1Ham, 3 ago 2026', 'Eles apontam uma IA para mais de cem projetos do Bitcoin, e mandam procurar falha.', 'O motor principal é o Kimi K3. Um modelo aberto, chinês, que qualquer um pode baixar.',
     txt=[('"Gastei mais de US$ 10 mil procurando falhas em mais de 100 bibliotecas do Bitcoin."', 0, 1), ('Kimi K3: modelo aberto', 1)], z={'1': [1.2, 50, 35]})
post('docbtc', '@DocumentingBTC, 7 ago 2026', 'Em pouco mais de um dia, são quase cinco mil achados, em trezentos e noventa projetos.', 'Oitenta e cinco deles, críticos. Tudo avisado em segredo para quem podia consertar.',
     txt=[('Quase 5 mil achados em 390 projetos', 0, 1), ('85 críticos', 1)], z={'1': [1.15, 50, 75]}, extra=' · Bitcoin News')
post('btcpay', '@BtcpayServer, 7 ago 2026', 'E a pressa fazia sentido. Nesta, que é usada por lojas, a falha já estava sendo explorada.', txt=[('"Uma falha crítica está sendo explorada agora. Atualizem."', 0)])
sl(frame(vid('mina2', out=1), vid('wuille2', 1)), 'E o miolo do Bitcoin? O código que guarda a matemática passou quase limpo. Dois defeitos pequenos, na conta de um dos desenvolvedores.',
   'Ou seja: a casa tinha janela aberta. Mas a fundação aguentou. Até dezembro.', src=f'Compass Mining e SF Bitcoin Developers ({YT}) · TFTC')

# --- dezembro
divisor('Dezembro', 'Dezembro.')
sl(frame(pic('nsa')), 'Dia dois. A NSA, a agência de espionagem americana, manda acelerar a troca da criptografia dos sistemas do governo.',
   'O motivo: empresas de IA descobriram alguma coisa. Ela não diz o quê.', src='NSA, domínio público · comunicado de 2 dez 2026')
linha('Bitcoin (BTC)', '28 de novembro a 5 de dezembro de 2026', _P[:_i('05 21') + 1], [_i('02 12'), _i('03 13'), _min, _min],
      [(_i('02 12'), 'NSA avisa', 0, -34), (_i('03 13'), 'dia 3', 1, 52), (_min, 'US$ 41 mil', 2, 52)],
      'No dia do aviso, o Bitcoin vale cinquenta e nove mil dólares.', 'No dia seguinte, cai para a casa dos cinquenta e um.', 'Dia cinco, bate quarenta e um mil.', 'Trinta por cento, em três dias.', src='Dados: CoinGecko, de hora em hora', pre='US$', base=_i('02 23'))
post('chen', '@markchen90, 4 dez 2026', 'No meio da queda, corre um boato: a OpenAI teria achado um jeito de quebrar quase toda a criptografia.', 'O chefe de pesquisa da OpenAI desmente. Mas avisa: levem a troca a sério.',
     txt=[('O boato: "A maior parte da criptografia será afetada"', 0, 1), ('"A OpenAI não provou P=BQP. O boato não deve abafar a recomendação do governo."', 1)], z={'0': [1.15, 50, 75], '1': [1.2, 50, 25]})
sl(frame(pag('pg_joint', 0, 0, {'1': [1.5, 46, 100], '3': [1.6, 46, 85]})), 'Dia cinco, vem a confirmação. Uma nota conjunta de duas concorrentes: Anthropic e OpenAI.',
   'Testando modelos que ainda não foram lançados, as duas acharam fraquezas na matemática que protege a internet.', 'Cada uma achou sozinha. E as fraquezas sempre estiveram lá.', 'Elas dizem que não há ameaça imediata, e não dizem quais contas são.', src='Anthropic e OpenAI, 5 dez 2026')
sl(frame(vid('back', out=1), pic('bombe', 1, 2), vid('quantum2', 2)), 'O Bitcoin foi citado? Não.',
   'Mas fontes do New York Times dizem que a fraqueza é nas curvas elípticas. É a mesma família de conta que o Bitcoin usa.', 'E talvez nem precise de computador quântico. O ataque custaria de centenas de milhões a bilhões de dólares.', src=f'Cointelegraph e IBM Research ({YT}) · Bombe de Turing, Wikimedia Commons (CC BY-SA 4.0) · New York Times')
post('trein', '@joaotrein, 4 dez 2026', 'E o brasileiro, claro, já estava pensando no futuro.', 'Imagina explicar para os seus filhos que você não comprou bitcoin a quarenta mil porque ficou com medo de inteligência artificial.', z={'1': [1.2, 50, 30]})
post('renno', '@RennoGuil, 4 dez 2026', 'Teve até trocadilho: em 2020, pandemia, quatro mil dólares. Em 2026, a doença é a IA. Quarenta mil.', z={'0': [1.2, 50, 30]})

divisor('Como uma IA acharia o caminho', 'Como uma IA acharia o caminho.')
sl(frame(vid('mina3', out=1), pic('fazenda', 1)), 'Primeiro, o jeito que não funciona: chutar.',
   'Mesmo com o melhor método conhecido, e um trilhão de trilhões de contas por segundo, levaria uns dez milhões de anos.', src=f'Compass Mining ({YT}) · Wikimedia Commons (CC BY 2.0) · conta: 2 elevado a 128 passos')
sl(frame(pic('bombe'), leg('Atalho', 'a Bombe, usada contra a Enigma', 1)), 'Então ninguém chuta. Procura atalho. Na Segunda Guerra, os ingleses não testaram todas as combinações da Enigma.',
   'Eles adivinhavam um pedaço da mensagem, tipo a previsão do tempo, e a máquina só testava o que combinava com aquilo.', src='Bombe, Bletchley Park, Wikimedia Commons (CC BY-SA 4.0)')
sl(frame(pic('anthropic', out=1), pag('pg_notes', 1, 0, {'2': [1.5, 100, 90]})), 'Achar atalho é trabalho de matemático: ter uma ideia, testar, errar, tentar outra. Uma IA faz isso milhares de vezes, sem cansar.',
   'E tem um detalhe que ajuda: aqui, dá para conferir. Se a ideia funciona, a chave abre. Se não funciona, joga fora.',
   'Olha esse repositório do Claude. Mais de oitenta por cento é Lean, uma linguagem em que o computador confere se a prova está certa.', src='Wikimedia Commons (CC BY 2.0) · github.com/anthropics/crypto-notes')
sl(frame(vid('quantum', out=1), vid('quantum2', 1)), 'É por isso que os laboratórios chegaram antes do computador quântico.',
   'Todo mundo esperava que a ameaça viesse desta máquina aqui. Pode ter vindo de um chat.', src=f'IBM Research ({YT})')

# --- e se
divisor('E se quebrar?', 'E se quebrar?')
sl(frame(pag('pg_ruffing', 0, 0, {'1': [1.55, 53, 50], '2': [1.7, 53, 60]})), 'Quem fez essa conta foi Tim Ruffing. Ele ajuda a manter o código que protege as chaves do Bitcoin.',
   'O pior cenário dele: a parte cara do ataque se paga uma vez só.', 'É como construir uma máquina que abre um tipo de fechadura. A máquina é cara. Mas, no Bitcoin, todas as fechaduras são do mesmo tipo.', src='Tim Ruffing, Delving Bitcoin, 12 dez 2026')
sl(frame(pic('genesis', out=1), vid('mina3', 1, 2), pic('moeda', 2)), 'Os primeiros cofres seriam os mais antigos. Um milhão e cem mil bitcoins atribuídos ao Satoshi, parados desde o começo.',
   'Se um dia eles se mexerem, só existem duas explicações. Ou o Satoshi voltou, ou alguém achou o caminho de volta.', 'O preço nem espera a resposta.', src=f'Bloco gênese, domínio público · Compass Mining ({YT})')
sl(frame(vid('atm2', out=1), vid('mina4', 1), leg('15 de março de 2027', 'o Chrome começa a largar uma dessas curvas', 1)), 'E o estrago não para no Bitcoin.', 'Curvas elípticas também protegem o site do seu banco e as suas mensagens. O Chrome já marcou data para começar a largar uma delas: março de 2027.', src=f'General Bytes e Compass Mining ({YT}) · Google')
_C = lambda n, t, s, *v: (n, t, s, v)
for n, t, s, bg, nar in [
    ('1', 'O laboratório fechado acha primeiro', 'e avisa', pic('dario', out=1) + pic('altman', 1), ('Quem pode achar esse caminho? Possibilidade um: um laboratório fechado acha primeiro, e avisa. Pelo que se sabe, é o que está acontecendo agora.', 'A parte ruim: a segurança do seu dinheiro depende de confiar que eles contaram tudo.')),
    ('2', 'Alguém acha e fica quieto', 'e leva aos poucos', pic('vault', out=1) + pic('ledger', 1), ('Possibilidade dois: alguém acha, e fica quieto. Vai abrindo cofre pequeno, devagar.', 'Cada vítima acharia que perdeu a senha.')),
    ('3', 'Um modelo aberto chega lá', 'e todo mundo tem a chave', pic('fazenda', out=1) + vid('mina2', 1), ('Possibilidade três: daqui a um tempo, um modelo aberto chega no mesmo lugar.', 'As duas empresas dizem isso na própria nota: os laboratórios americanos não são os únicos. Aí, não tem mais segredo para guardar.')),
    ('4', 'O ataque não funciona no Bitcoin', 'ou é caro demais', vid('mina1', out=1) + pic('moedas', 1), ('Possibilidade quatro: a fraqueza não vale para a curva do Bitcoin, ou custa caro demais para compensar.', 'Até hoje, ninguém mostrou uma única chave quebrada.'))]:
    sl(frame(bg, leg(t, s)), *nar, src=f'Wikimedia Commons e Compass Mining ({YT})')
post('pump', '@lilpump, 6 dez 2026', 'E aí vem a briga: o que fazer com as moedas do Satoshi? Congelar, ou deixar roubarem?', 'O debate ficou tão grande, que o rapper Lil Pump publicou a opinião dele sobre criptografia pós-quântica.',
     txt=[('"Minha própria pesquisa na área levou a conclusões parecidas."', 1)], z={'1': [1.2, 50, 40]})
post('clav', '@clavicular, 6 dez 2026', 'E o streamer Clavicular respondeu, com toda a educação, que tomar as moedas do Satoshi abre um precedente perigoso.', 'O post do rapper passou de cinquenta mil curtidas. O Bitcoin é isso.',
     txt=[('"Discordamos sobre confiscar o Satoshi. Vira uma ladeira escorregadia."', 0)], z={'0': [1.2, 50, 35], '1': [1.2, 50, 90]})

# --- defesa
divisor('A IA do outro lado', 'A IA do outro lado.')
post('nove', '@TheBlueMatt, 3 dez 2026', 'Um dia depois do aviso da NSA, nove dos principais desenvolvedores assinam uma carta.', 'Não sabemos de nenhum ataque concreto. Mas a hora de agir é agora.',
     txt=[('"Assinaturas pós-quânticas no Bitcoin são a nossa prioridade máxima."', 0, 1), ('"Não sabemos de nenhum ataque concreto... mas a hora de agir é agora."', 1)], z={'0': [1.2, 50, 35]}, extra=' · Bitcoin Magazine')
sl(frame(vid('wuille2', out=1), pag('pg_design', 1, 0, {'2': [1.6, 50, 80]})), 'Quatro dias depois, sai o primeiro projeto. Trocar a fechadura do Bitcoin.',
   'A nova usa duas proteções. Uma curva bem maior, para o dia a dia.', 'E uma reserva que não depende de curva nenhuma. Se a matemática das curvas cair, a reserva segura.', src=f'SF Bitcoin Developers ({YT}) · Delving Bitcoin, 7 dez 2026')
sl(frame(pag('pg_notes', 0, 0, {'1': [1.4, 2, 62]})), 'E no dia vinte e dois, acontece a virada desta história.', 'A Anthropic, uma das empresas que acharam a fraqueza, publica duzentas e vinte e duas notas de criptografia. Todas escritas pelo Claude.', src='github.com/anthropics/crypto-notes, 22 dez 2026')
post('dezessete', '@BitcoinMagazine, 22 dez 2026', 'Uma delas é uma revisão da defesa do Bitcoin. Dezessete capítulos.', 'O Claude prova que, nas condições ideais, forjar a assinatura de reserva é quase tão difícil quanto chutar a chave.',
     'E acha um furo: dava para cumprir a regra no papel, com uma reserva que não protegia ninguém.', txt=[('17 capítulos sobre a defesa do Bitcoin', 0, 1), ('"Forjar é quase tão difícil quanto força bruta."', 1, 2), ('Uma reserva de mentira passaria na regra', 2)], z={'0': [1.15, 50, 25], '2': [1.15, 50, 60]}, extra=' · Yahoo Finance · Bitcoin News')
sl(frame(vid('mina4', out=1), pag('pg_notes', 1)), 'Achar isso agora custa um rascunho. Achar depois, com quase um trilhão de dólares em cima, custaria as moedas de alguém.',
   'É nota de trabalho, sem revisão de gente de fora. E o projeto já mudou desde então. Mas, desta vez, a IA revisou a fechadura antes de ela ir para a porta.', src=f'Compass Mining ({YT}) · github.com/anthropics/crypto-notes')
_f = _i('22 23')
linha('Bitcoin (BTC)', '28 de novembro a 24 de dezembro de 2026', _P, [_min, _f, len(_P) - 1],
      [(_min, 'medo da IA', 0, 52), (_f, 'a IA revisa a defesa', 1, -34)], 'O mercado também viu. Ele tinha caído com medo da inteligência artificial.', 'E subiu de quarenta e cinco para quarenta e oito mil no dia em que o Claude revisou a defesa.', 'Ainda longe dos cinquenta e nove de antes.', src='Dados: CoinGecko, de hora em hora', pre='US$', base=_i('02 23'))
post('mayall', '@jpmayall, 22 dez 2026', 'Um brasileiro resumiu: o mercado vendeu com medo de uma IA, e recomprou depois que a mesma IA fez um rascunho.', z={'0': [1.2, 50, 15]})

# --- você
divisor('O que muda para você', 'O que muda para você.')
sl(frame(pic('ledger', out=1), vid('trezor', 1, 2), vid('loja2', 2)), 'Se você tem bitcoin, três coisas. Um: não reutilize endereço. Na maioria das carteiras de hoje, a chave pública só aparece quando você gasta.',
   'Dois: siga os avisos da sua carteira. No caso da Coldcard, só atualizar não bastava. Era preciso criar uma chave nova.', 'Três: nunca digite as suas doze palavras em lugar nenhum. Nem no ChatGPT. Aí não precisa quebrar matemática nenhuma.', src=f'Wikimedia Commons (CC BY-SA 2.0) · Trezor e Cointelegraph ({YT})')
sl(frame(vid('mina1', out=1), pic('moedas', 1)), 'E tem gente se mexendo. Em um mês, um milhão e setecentos mil bitcoins saíram de endereços com a chave exposta. É o recorde.',
   'Ainda sobram mais de cinco milhões e meio. As moedas do Satoshi estão entre elas.', src=f'Compass Mining ({YT}) · Glassnode, 22 e 23 dez 2026')
sl(frame(pic('vault', out=1), vid('mina2', 1, 2), pic('moeda', 2)), 'Então, a IA vai quebrar o Bitcoin? Hoje, ninguém mostrou que consegue.',
   'O que ela já fez foi começar uma corrida. De um lado, quem procura a falha para roubar. Do outro, quem procura para consertar.', 'Os dois lados usam a mesma ferramenta. Ganha quem achar primeiro.', src=f'Compass Mining ({YT}) · Wikimedia Commons')
