"""Lista os bonus mais fortes do mod, do mais exagerado ao menos.

  python ferramentas/bonus.py           mostra os 30 primeiros
  python ferramentas/bonus.py --md      reescreve docs/BONUS_EXAGERADOS.md

Pontos = soma dos bonus (10% = 10 pontos) x duracao (5 anos = 1). E so um jeito de ordenar, nao uma regra do jogo.
"""
import os, re, sys
from pdx import RAIZ, achar_jogo, analisar, arquivos, chaves_loc, ler

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
TEMPO = {'short_modifier_time': 2.5, 'normal_modifier_time': 5, 'long_modifier_time': 10, 'very_long_modifier_time': 20}
TIPOS = {}  # efeito -> (e porcentagem, sinal: 1 = mais e melhor, -1 = menos e melhor)


def rel(f):
    return os.path.relpath(f, RAIZ).replace('\\', '/')


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def limpo(t, loc=None, nivel=0):
    """tira a formatacao do jogo e troca os codigos pelos nomes"""
    def nome(k):
        for c in (k, 'concept_' + k):
            if loc and c in loc and nivel < 4:
                return limpo(loc[c], loc, nivel + 1)
        return re.sub(r'^(concept|building|bg)_', '', k).replace('_', ' ')
    t = re.sub(r"\[Concept\('(\w+)', *'([^']*)'\)[^\]]*\]", r'\2', t)
    t = t.replace('[Nbsp]', ' ')
    t = re.sub(r'\$(\w+)(?:\|\w+)?\$', lambda m: nome(m[1]), t)
    t = re.sub(r"\[\w+\('(\w+)'\)[^\]]*\]", lambda m: nome(m[1]), t)
    t = re.sub(r'\[(\w+)(?:\|\w+)?\]', lambda m: nome(m[1]), t)
    return re.sub(r'\s+', ' ', re.sub(r'#\w+ ?|#!|@\w+!', '', t).replace('\\n', ' ')).strip()


def textos():
    d = {}
    for base in [achar_jogo()]:
        for f, i in {(a, 0) for a, _ in chaves_loc(base, 'braz_por')[0].values()}:
            for m in re.finditer(r'^\s*([\w.\-]+):\d*\s*"(.*)"', ler(f), re.M):
                d[m.group(1)] = m.group(2)
    for f in arquivos(RAIZ, 'localization', ext='braz_por.yml'):
        for m in re.finditer(r'^\s*([\w.\-]+):\d*\s*"(.*)"', ler(f), re.M):
            d[m.group(1)] = m.group(2)
    return d


def porcento(k, n):
    return TIPOS[k][0] if k in TIPOS else ('_mult' in k or 'throughput' in k or n != int(n))


def efeito(k, v, loc):
    t = limpo(loc.get(k) or loc.get('modifier_' + k) or '', loc)
    t = re.sub(r'^Throughput da construção (de|do|da) ', 'Produção de ', t[:1].upper() + t[1:])
    t = re.sub(r'^Throughput (de|do|da) ', 'Produção de ', t)
    if not t or len(t) > 90 or '[' in t:
        t = k
    n = num(v)
    s = f"{n * 100:+g}%" if porcento(k, n) else f"{n:+g}"
    return f"{t} {s}".replace('.', ',') if t != k else f'{t} {s}'


def pontos(k, v):
    """positivo = bom para o jogador"""
    n = num(v)
    if n is None:
        return 0
    p = min(abs(n) * 100, 100) if porcento(k, n) else min(abs(n) * 3, 30)
    s = TIPOS.get(k, (0, 1))[1]
    return p if (n > 0) == (s >= 0) else -p


def tempo(no):
    for k, f in (('days', 1 / 365), ('months', 1 / 12), ('years', 1)):
        v = no.texto(k)
        if v is not None:
            a = TEMPO.get(v) or (num(v) or 0) * f
            return a if a else None
    return None


def main():
    jogo = achar_jogo()
    if not jogo:
        sys.exit('Precisa do Victoria 3 instalado.')
    for f in arquivos(jogo, 'common', 'modifier_type_definitions'):
        for n in analisar(ler(f))[0]:
            if n.k and isinstance(n.v, list):
                TIPOS[n.k] = (n.texto('percent') == 'yes', {'bad': -1, 'neutral': 0}.get(n.texto('color'), 1))
    loc = textos()
    mods = {}
    for f in arquivos(RAIZ, 'common', 'static_modifiers'):
        for n in analisar(ler(f))[0]:
            if n.k and isinstance(n.v, list):
                ef = [(x.k, x.v) for x in n.v if x.k and x.k != 'icon' and num(x.v) is not None]
                mods[re.sub(r'^[A-Z_]+:', '', n.k)] = (ef, sum(pontos(*e) for e in ef), rel(f), n.linha)
    linhas, eventos, gratis = [], 0, 0
    fontes = [(f, 'evento') for f in arquivos(RAIZ, 'events')] + [(f, 'decisão') for f in arquivos(RAIZ, 'common', 'decisions')] \
        + [(f, 'diário') for f in arquivos(RAIZ, 'common', 'journal_entries')] + [(f, 'botão') for f in arquivos(RAIZ, 'common', 'scripted_buttons')]
    for f, tipo in fontes:
        for topo in analisar(ler(f))[0]:
            if not topo.k or not isinstance(topo.v, list):
                continue
            blocos = topo.filhos('option') if tipo == 'evento' else [topo]
            for o in blocos + (topo.filhos('immediate') if tipo == 'evento' else []):
                opc = limpo(loc.get(o.texto('name') or '', ''), loc) if tipo == 'evento' and o.k == 'option' else ''
                for n in o.todos():
                    if n.k != 'add_modifier':
                        continue
                    nome = n.v if isinstance(n.v, str) else n.texto('name')
                    if nome not in mods:
                        continue
                    anos = None if isinstance(n.v, str) else tempo(n)
                    mult = 1 if isinstance(n.v, str) else num(n.texto('multiplier')) or 1
                    ef, p, fm, lm = mods[nome]
                    peso = 6 if anos is None else anos / 5
                    linhas.append(dict(p=p * mult * peso, anos=anos, tipo=tipo, id=topo.k, onde=f'{rel(f)}:{n.linha}', opc=opc,
                                       titulo=limpo(loc.get(topo.texto('title') or topo.k, topo.k), loc), nome=nome, ef=ef,
                                       def_=f'{fm}:{lm}'))
    # mesmo bonus no mesmo lugar uma vez so
    vistos, unicos = set(), []
    for l in sorted(linhas, key=lambda l: -l['p']):
        if (l['id'], l['nome']) not in vistos:
            vistos.add((l['id'], l['nome']))
            unicos.append(l)
    perm = [l for l in unicos if l['anos'] is None and l['p'] > 0]
    longo = [l for l in unicos if l['anos'] and l['anos'] >= 19 and l['p'] > 0]

    def item(l):
        dur = 'para sempre' if l['anos'] is None else f"{l['anos']:g} anos".replace('.', ',')
        ef = '; '.join(efeito(k, v, loc) for k, v in l['ef'])
        op = f' Opção: "{l["opc"]}".' if l['opc'] else ''
        return (f"**{l['titulo']}** ({l['tipo']} `{l['id']}`), {dur}, {l['p']:.0f} pontos.{op}\n   - O que dá: {ef}\n"
                f"   - Tempo: `{l['onde']}` · Valores: `{l['nome']}` em `{l['def_']}`")

    if '--md' not in sys.argv:
        for i, l in enumerate(unicos[:30], 1):
            print(f'{i}. {item(l)}\n')
        return print(f'{len(perm)} bônus para sempre, {len(longo)} de 20 anos.')
    os.makedirs(os.path.join(RAIZ, 'docs'), exist_ok=True)
    with open(os.path.join(RAIZ, 'docs', 'BONUS_EXAGERADOS.md'), 'w', encoding='utf-8', newline='\n') as h:
        h.write(f"""# Bônus mais fortes do mod

Lista feita por `python ferramentas/bonus.py --md`. Rode de novo depois de mudar os bônus.

Hoje são **{len(perm)} bônus que nunca acabam** e **{len(longo)} que duram 20 anos**. Os jogadores reclamam que o Brasil fica forte demais.

Os pontos só servem para ordenar: soma dos bônus (10% = 10 pontos) vezes a duração (5 anos = 1, para sempre = 6).
Um bônus sem prazo pode fazer sentido, por exemplo quando é prêmio de uma obra enorme. Quem decide é você.

Para dar prazo a um bônus, troque ou acrescente a linha `days` onde diz "Tempo":

```
add_modifier = {{
	name = nome_do_bonus
	days = normal_modifier_time
}}
```

`short_modifier_time` = 2,5 anos · `normal_modifier_time` = 5 anos · `long_modifier_time` = 10 anos · `very_long_modifier_time` = 20 anos

## Os 40 primeiros

""")
        for i, l in enumerate(unicos[:40], 1):
            h.write(f'{i}. {item(l)}\n')
        h.write('\n## Todos os que nunca acabam\n\n')
        for l in perm:
            h.write(f"- {l['titulo']} ({l['tipo']} `{l['id']}`): `{l['nome']}` em `{l['onde']}`\n")
    print('docs/BONUS_EXAGERADOS.md refeito.')


main()
