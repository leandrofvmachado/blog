"""Página do artefato: artefato/index.html + descricao.txt.   python3 pagina.py <pasta do filme>
Lê <pasta>/capitulos.txt e <pasta>/pagina_texto.py, que define: TITULO, BUSCA, CORES (claro, escuro, caixa clara, caixa escura), RESUMO [parágrafos], FATO, FONTES, CREDITOS (texto; URL vira link)."""
import html, os, re, sys
D = os.path.abspath(sys.argv[1]); exec(open(D + '/pagina_texto.py').read()); os.makedirs(D + '/artefato', exist_ok=True)
E = lambda t: re.sub(r'(https?://[^\s<]+)', r'<a href="\1">\1</a>', html.escape(t.strip())).replace('\n', '<br>')
caps = [(sum(int(x) * 60 ** k for k, x in enumerate(reversed(l[:5].split(':')))), l[:5], l[6:].strip()) for l in open(D + '/capitulos.txt') if l.strip()]
tpl = open(os.path.dirname(os.path.abspath(__file__)) + '/pagina.html').read()
for k, v in {'TITULO': html.escape(TITULO), 'BUSCA': html.escape(BUSCA), 'COR1': CORES[0], 'COR2': CORES[1], 'BOX1': CORES[2], 'BOX2': CORES[3],
             'CAPS': ''.join(f'<li><button data-t="{s}"><b>{m}</b>{html.escape(n)}</button></li>' for s, m, n in caps),
             'RESUMO': ''.join(f'<p>{E(p)}</p>' for p in RESUMO), 'FATO': E(FATO), 'FONTES': E(FONTES), 'CREDITOS': E(CREDITOS)}.items(): tpl = tpl.replace('{{' + k + '}}', v)
assert '{{' not in tpl; open(D + '/artefato/index.html', 'w').write(tpl)
d = '\n\n'.join(RESUMO) + '\n\n' + open(D + '/capitulos.txt').read() + f'\nO QUE É FATO\n{FATO}\n\nFONTES\n{FONTES.strip()}\n\nCRÉDITOS\n{CREDITOS.strip()}\n'
open(D + '/descricao.txt', 'w').write(d); print('pagina ok; descrição', len(d), 'caracteres' + (' > 5000: CORTAR' if len(d) > 5000 else ''))
