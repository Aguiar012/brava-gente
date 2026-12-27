"""Confere se o mod esta inteiro. Nao muda nada no mod.

  python ferramentas/verificar.py              confere tudo e mostra so os problemas NOVOS
  python ferramentas/verificar.py --todos      mostra tambem os problemas antigos, ja conhecidos
  python ferramentas/verificar.py --log        le o error.log da ultima vez que o jogo abriu
  python ferramentas/verificar.py --aceitar    guarda os problemas de agora como "antigos" (use so de proposito)
  python ferramentas/verificar.py --nomes      depois de um patch do jogo: refaz a lista de nomes usada no GitHub
"""
import collections, gzip, json, os, re, sys
from pdx import (NOMES, PASTAS_DO_MOD, RAIZ, achar_jogo, analisar, arquivos, chaves_loc, ler, nomes, nomes_do_jogo)

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ANTIGOS = os.path.join(RAIZ, 'ferramentas', 'problemas_antigos.txt')
ID_DO_MOD = 'brz.brasil_historico_buff'
IDIOMAS = {'braz_por': 'português', 'english': 'inglês'}
PREFIXOS = {'s': 'estado', 'sr': 'regiao estrategica', 'law_type': 'lei', 'cu': 'cultura', 'rel': 'religiao', 'je': 'diario',
            'ideology': 'ideologia', 'g': 'mercadoria', 'company_type': 'companhia', 'c': 'pais', 'ig': 'grupo de interesse',
            'bt': 'predio', 'py': 'partido', 'amendment_type': 'emenda'}
CHAVES = {'add_modifier': 'modificador', 'remove_modifier': 'modificador', 'has_modifier': 'modificador',
          'add_enactment_modifier': 'modificador', 'trigger_event': 'evento', 'is_building_type': 'predio',
          'has_building': 'predio', 'has_technology_researched': 'tecnologia', 'add_technology_researched': 'tecnologia',
          'has_journal_entry': 'diario', 'has_template': 'modelo de personagem', 'template': 'modelo de personagem',
          'has_state_trait': 'traco de estado', 'is_pop_type': 'tipo de pop', 'has_trait': 'traco de personagem',
          'has_institution': 'instituicao', 'activate_production_method': None}
problemas = []  # (texto estavel para comparar, onde)


def p(rel, linha, msg):
    problemas.append((f'{rel} | {msg}', linha))


def rel(f):
    return os.path.relpath(f, RAIZ).replace('\\', '/')


def conferir():
    mod_txt = [f for d in ('common', 'events', 'map_data', 'gfx') for f in arquivos(RAIZ, d)]
    mod_rel = {rel(f).lower() for f in mod_txt}
    jogo, pasta = nomes_do_jogo(mod_rel)
    meus = nomes(RAIZ)
    tem = lambda tipo, n: n in meus.get(tipo, ()) or n in jogo.get(tipo, ())
    print('Jogo:', pasta or 'não instalado aqui, usei a lista de nomes guardada')

    # 1. metadata
    try:
        meta = json.loads(ler(os.path.join(RAIZ, '.metadata', 'metadata.json')))
        if meta.get('id') != ID_DO_MOD:
            p('.metadata/metadata.json', 1, f'o "id" mudou. Precisa ser {ID_DO_MOD}, senão quem já assina perde o mod')
    except ValueError as e:
        p('.metadata/metadata.json', 1, f'arquivo quebrado: {e}')

    # 2. BOM e chaves
    arvores = {}
    for f in mod_txt + arquivos(RAIZ, 'gui', ext='.gui') + arquivos(RAIZ, 'localization', ext='.yml'):
        with open(f, 'rb') as h:
            b = h.read()
        if not b.startswith(b'\xef\xbb\xbf') and not f.endswith('.gui'):
            p(rel(f), 1, 'falta salvar como "UTF-8 com BOM"' + (' (o jogo não carrega o texto sem isso)' if f.endswith('.yml') else ''))
        try:
            b.decode('utf-8-sig')
        except UnicodeDecodeError:
            p(rel(f), 1, 'não está em UTF-8: os acentos vão sair errados')
        if not f.endswith('.yml'):
            t, erro = analisar(ler(f))
            arvores[f] = t
            if erro:
                p(rel(f), erro[0], erro[1])

    # 3. textos
    loc = {}
    for idi, nome in IDIOMAS.items():
        loc[idi], rep = chaves_loc(RAIZ, idi)
        for k, f, i, (f2, i2) in rep:
            p(rel(f), i, f'texto repetido: {k} (já existe em {rel(f2)}, só um dos dois vale)')
        for f in arquivos(RAIZ, 'localization', ext='.yml'):
            if not f.endswith(f'l_{idi}.yml'):
                continue
            linhas = ler(f).split('\n')
            cab = next((l.strip() for l in linhas if l.strip() and not l.strip().startswith('#')), '')
            if cab != f'l_{idi}:':
                p(rel(f), 1, f'a primeira linha precisa ser "l_{idi}:"')
            for i, l in enumerate(linhas, 1):
                m = re.match(r'\s+[\w.\-\']+:\d*(.*)$', l)
                if m and not re.match(r'\s*".*"\s*(#.*)?$', m.group(1)):
                    p(rel(f), i, 'texto sem aspas de abrir ou fechar: ' + l.strip().split(':')[0])
                if m and "\\'" in l:
                    p(rel(f), i, "tire a barra antes do apóstrofo (\\' vira '): " + l.strip().split(':')[0])
                for c in re.findall(r'\[([^\]\[]+)\]', l) if m else ():
                    if not re.match(r'\w+(\|\w+)?$|\w+[.(]', c):
                        p(rel(f), i, f'texto solto entre colchetes [{c}]: o jogo acha que é comando. Tire os colchetes')
    a, b = (set(loc[i]) for i in IDIOMAS)
    for k in sorted(a - b):
        p(rel(loc['braz_por'][k][0]), loc['braz_por'][k][1], f'texto só em português, falta em inglês: {k}')
    for k in sorted(b - a):
        p(rel(loc['english'][k][0]), loc['english'][k][1], f'texto só em inglês, falta em português: {k}')

    def texto(k, f, linha, oque):
        if not k or not re.fullmatch(r'[\w.\-]+', k):
            return
        faltam = [n for i, n in IDIOMAS.items() if k not in loc[i] and k not in jogo['texto']]
        if len(faltam) == 2:
            p(rel(f), linha, f'{oque} sem texto: {k}')

    # 4. eventos repetidos
    onde = {}
    for f, t in arvores.items():
        if rel(f).startswith('events/'):
            for n in t:
                if n.k and isinstance(n.v, list) and re.search(r'\.\d+$', n.k):
                    if n.k in onde:
                        p(rel(f), n.linha, f'evento repetido: {n.k} (já existe em {rel(onde[n.k])}, só o primeiro vale)')
                    elif n.k in jogo['evento']:
                        p(rel(f), n.linha, f'evento repetido: {n.k} já existe no jogo')
                    onde[n.k] = f

    # 5. nomes que nao existem, textos dos eventos, imagens
    def usa(tipo, n, f, linha):
        n = n.split('.')[0] if tipo != 'evento' else n
        if not n or n in ('yes', 'no') or re.search(r'[\$:@\[]', n) or n in ('ROOT', 'PREV', 'THIS', 'scope'):
            return
        if not tem(tipo, n):
            p(rel(f), linha, f'{tipo} que não existe: {n}')

    for f, t in arvores.items():
        r = rel(f)
        for topo in t:
            for n in topo.todos():
                for w in ([n.k] if n.k else []) + ([n.v] if isinstance(n.v, str) else []):
                    m = re.match(r'([a-z_]+):([A-Za-z_][\w]*)', w)
                    if m and m.group(1) in PREFIXOS:
                        usa(PREFIXOS[m.group(1)], m.group(2), f, n.linha)
                    elif re.fullmatch(r'geographic_region_\w+', w) and not r.startswith('common/geographic_regions'):
                        usa('regiao geografica', w, f, n.linha)
                if CHAVES.get(n.k):
                    if isinstance(n.v, str):
                        usa(CHAVES[n.k], n.v, f, n.linha)
                    else:
                        x = n.texto('id' if n.k == 'trigger_event' else 'name')
                        if x and n.k != 'template':
                            usa(CHAVES[n.k], x, f, n.linha)
                if n.k == 'add_journal_entry' and n.texto('type'):
                    usa('diario', n.texto('type'), f, n.linha)
                if n.k in ('texture', 'icon', 'background') and isinstance(n.v, str) and n.v.lower().startswith('gfx/'):
                    v = n.v.lower()
                    if not os.path.isfile(os.path.join(RAIZ, n.v)) and v.startswith('gfx/interface/') and v not in jogo['arquivo']:
                        p(r, n.linha, f'imagem que não existe: {n.v}')
                if n.k == 'video' and isinstance(n.v, str):
                    if n.v.startswith('gfx/'):
                        if r.startswith('gfx/') and not os.path.isfile(os.path.join(RAIZ, n.v)):
                            p(r, n.linha, f'vídeo que não existe: {n.v}')
                    else:
                        usa('video', n.v, f, n.linha)
                if n.k == 'custom_tooltip':
                    texto(n.v if isinstance(n.v, str) else n.texto('text'), f, n.linha, 'dica')
                if n.k == 'events' and r.startswith('common/on_actions'):
                    for e in n.filhos():
                        if e.k is None and isinstance(e.v, str) and '.' in e.v:
                            usa('evento', e.v, f, e.linha)
            if not topo.k or not isinstance(topo.v, list):
                continue
            nome = re.sub(r'^[A-Z_]+:', '', topo.k)
            if r.startswith('events/') and re.search(r'\.\d+$', nome):
                if nome.endswith('.0'):
                    p(r, topo.linha, f'evento com número 0: {nome} (o jogo não aceita e o evento nunca aparece; use outro número)')
                if topo.texto('hidden') != 'yes':
                    for q in ('title', 'desc', 'flavor'):
                        for n in topo.filhos(q):
                            if isinstance(n.v, str):
                                texto(n.v, f, n.linha, 'evento')
                            else:
                                for x in n.todos():
                                    if x.k == 'desc':
                                        texto(x.v if isinstance(x.v, str) else None, f, x.linha, 'evento')
                    if not topo.filhos('option'):
                        p(r, topo.linha, f'evento sem nenhuma opção: {nome}')
                    for o in topo.filhos('option'):
                        texto(o.texto('name'), f, o.linha, 'opção de evento')
            if r.startswith('common/static_modifiers/'):
                texto(nome, f, topo.linha, 'modificador')
                for n in topo.filhos():
                    if n.k and n.k != 'icon' and not tem('tipo de modificador', n.k):
                        p(r, n.linha, f'efeito que não existe: {n.k} (em {nome})')
            if r.startswith('common/journal_entries/') and not topo.filhos('activation_description'):
                p(r, topo.linha, f'diário sem activation_description: {nome}')
            if r.startswith(('common/decisions/', 'common/journal_entries/', 'common/laws/')):
                texto(nome, f, topo.linha, 'item')

    # 6. arquivos do jogo trocados por inteiro
    copias = sorted(x for x in mod_rel if x in jogo['caminho'])
    if copias and '--todos' in sys.argv:
        print(f'\n{len(copias)} arquivos do mod trocam o arquivo inteiro do jogo. Depois de cada patch, compare com o original:')
        for c in copias:
            print('  ', c)


def ler_log():
    base = os.path.expanduser('~/Documents/Paradox Interactive/Victoria 3/logs/error.log')
    if not os.path.isfile(base):
        import ctypes.wintypes as w, ctypes
        b = ctypes.create_unicode_buffer(w.MAX_PATH)
        ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, b)
        base = os.path.join(b.value, 'Paradox Interactive', 'Victoria 3', 'logs', 'error.log')
    i = sys.argv.index('--log') + 1
    if i < len(sys.argv) and not sys.argv[i].startswith('--'):
        base = sys.argv[i]
    if not os.path.isfile(base):
        sys.exit('Não achei o error.log. Abra o jogo com o mod uma vez, ou passe o caminho: --log "C:\\...\\error.log"')
    import glob, time
    # o jogo divide o log em pedacos (error.1.log, error.2.log...); junta os da ultima vez que abriu
    ini = os.path.join(os.path.dirname(base), 'code_revisions.log')
    ini = os.path.getmtime(ini) - 60 if os.path.isfile(ini) else 0
    partes = [x for x in glob.glob(os.path.join(os.path.dirname(base), 'error*.log')) if os.path.getmtime(x) >= ini] or [base]
    print('Lendo', base, f'({len(partes)} arquivos) | gravado em', time.strftime('%d/%m/%Y %H:%M', time.localtime(os.path.getmtime(base))))
    tudo = '\n'.join(ler(x) for x in partes)
    # qual pasta o Launcher ligou da ultima vez
    lista = os.path.join(os.path.dirname(os.path.dirname(base)), 'content_load.json')
    if os.path.isfile(lista):
        ligados = [os.path.normcase(os.path.realpath(m.get('path', ''))) for m in json.loads(ler(lista)).get('enabledMods', [])]
        if os.path.normcase(os.path.realpath(RAIZ)) not in ligados:
            print('ATENÇÃO: esta pasta não está ligada no Launcher. O log pode ser de outro jogo, ou da versão da Steam do mod.')
    nossos = {rel(f).lower() for d in ('common', 'events', 'gui', 'map_data', 'gfx') for e in ('.txt', '.gui')
              for f in arquivos(RAIZ, d, ext=e)}
    blocos = re.split(r'\n(?=\[\d\d:\d\d:\d\d\])', tudo)
    cont = collections.Counter()
    for b in blocos:
        if 'Failed to read key reference' in b:  # save feito com outros mods; nao e culpa deste
            continue
        achou = next((x for x in re.findall(r"[\w./\\-]+\.(?:txt|gui|yml)", b.lower().replace('\\', '/'))
                      if x in nossos or 'zz_brz' in x), None)
        if achou or re.search(r'\bbrz_', b):
            cont[re.sub(r'\s+', ' ', re.sub(r'^\[[^\]]*\](\[[^\]]*\]:?)*', '', b)).strip()[:300]] += 1
    print(f'{len(blocos)} erros no total, {sum(cont.values())} falam deste mod.\n')
    for t, n in cont.most_common(40):
        print(f'{n:6}x  {t}\n')


def main():
    if '--log' in sys.argv:
        return ler_log()
    if '--nomes' in sys.argv:
        if not achar_jogo():
            sys.exit('Precisa do Victoria 3 instalado.')
        d, jogo = nomes_do_jogo()
        d['evento'] = {n.k + ' ' + os.path.relpath(f, jogo).replace('\\', '/').lower()
                       for f in arquivos(jogo, 'events') for n in analisar(ler(f))[0] if n.k in d['evento']}
        with open(NOMES, 'wb') as h, gzip.GzipFile('', 'wb', 9, h, 0) as g:
            g.write(json.dumps({k: sorted(v) for k, v in sorted(d.items())}).encode())
        return print('Lista de nomes do jogo refeita.')
    conferir()
    agora = collections.OrderedDict()
    for t, linha in problemas:
        agora.setdefault(t, linha)
    if '--aceitar' in sys.argv:
        with open(ANTIGOS, 'w', encoding='utf-8', newline='\n') as h:
            h.write('# Problemas que já existiam. O verificador não reclama deles. Consertou algum? Rode com --aceitar.\n')
            h.write(''.join(t + '\n' for t in sorted(agora)))
        return print(f'{len(agora)} problemas guardados como antigos.')
    antigos = set(ler(ANTIGOS).split('\n')) if os.path.isfile(ANTIGOS) else set()
    novos = [t for t in agora if t not in antigos]
    lista = list(agora) if '--todos' in sys.argv else novos
    for t in lista:
        arq, msg = t.split(' | ', 1)
        print(f"{'NOVO  ' if t in novos else 'antigo'} {arq}:{agora[t]}  {msg}")
    print(f'\n{len(novos)} problemas novos, {len(agora) - len(novos)} antigos.')
    if novos:
        print('Conserte os novos antes de enviar.')
        sys.exit(1)
    print('TUDO CERTO, pode enviar.')


main()
