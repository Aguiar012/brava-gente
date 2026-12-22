"""Leitor dos arquivos de texto do Victoria 3. Usado pelas outras ferramentas; nao precisa mexer."""
import glob, gzip, json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOMES = os.path.join(RAIZ, 'ferramentas', 'nomes_do_jogo.json.gz')
PASTAS_DO_MOD = ['.metadata', 'common', 'events', 'gfx', 'gui', 'localization', 'map_data', 'thumbnail.png']
TOK = re.compile(r'#[^\n]*|"(?:\\.|[^"\\])*"|[{}]|\?=|[<>!=]=?|[^\s{}=<>!?"#]+|\n|\?')
OPS = {'=', '?=', '<', '>', '<=', '>=', '!=', '=='}


def ler(caminho):
    with open(caminho, encoding='utf-8-sig', errors='replace', newline=None) as f:
        return f.read()


class No:
    """chave op valor; valor e texto ou lista de No. Item solto de lista tem chave None."""
    __slots__ = ('k', 'op', 'v', 'linha')

    def __init__(s, k, op, v, linha):
        s.k, s.op, s.v, s.linha = k, op, v, linha

    def filhos(s, k=None):
        return [n for n in s.v if k is None or n.k == k] if isinstance(s.v, list) else []

    def texto(s, k):
        for n in s.filhos(k):
            if isinstance(n.v, str):
                return n.v
        return None

    def todos(s):
        yield s
        if isinstance(s.v, list):
            for n in s.v:
                yield from n.todos()


def analisar(txt):
    """Devolve (lista de No, erro de chaves ou None)."""
    toks, linha = [], 1
    for m in TOK.finditer(txt):
        t = m.group()
        if t == '\n':
            linha += 1
        elif t[0] != '#':
            toks.append((t, linha))
            linha += t.count('\n')
    raiz, pilha, erro, i = [], [], None, 0
    atual = raiz
    while i < len(toks):
        t, l = toks[i]
        if t == '}':
            if pilha:
                atual, _ = pilha.pop()
            elif not erro:
                erro = (l, 'fecha chave } sobrando')
            i += 1
            continue
        if t == '{':
            n = No(None, '', [], l)
            atual.append(n)
            pilha.append((atual, l))
            atual = n.v
            i += 1
            continue
        if i + 2 < len(toks) and toks[i + 1][0] in OPS:
            v = toks[i + 2][0]
            # "cor = hsv { }" e parecidos: a palavra antes da chave e so um rotulo
            j = i + 3
            if v not in '{}' and j < len(toks) and toks[j][0] == '{' and v in ('hsv', 'rgb', 'hsv360', 'hsb', 'list'):
                v, j = '{', j + 1
            if v == '{':
                n = No(t, toks[i + 1][0], [], l)
                atual.append(n)
                pilha.append((atual, l))
                atual = n.v
            else:
                atual.append(No(t, toks[i + 1][0], v.strip('"'), l))
            i = j
            continue
        atual.append(No(None, '', t.strip('"'), l))
        i += 1
    if pilha and not erro:
        erro = (pilha[-1][1], 'abre chave { que nunca fecha')
    return raiz, erro


def arquivos(base, *partes, ext='.txt'):
    r = glob.glob(os.path.join(base, *partes, '**', '*' + ext), recursive=True)
    return sorted(f for f in r if os.path.isfile(f))


def achar_jogo():
    """Pasta 'game' do Victoria 3, ou None."""
    cand = [os.environ.get('VIC3_GAME', '')]
    steam = [r'C:\Program Files (x86)\Steam', r'C:\Program Files\Steam', os.path.expanduser('~/.local/share/Steam'),
             os.path.expanduser('~/.steam/steam')]
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Valve\Steam') as k:
            steam.insert(0, winreg.QueryValueEx(k, 'SteamPath')[0])
    except Exception:
        pass
    libs = []
    for s in steam:
        vdf = os.path.join(s, 'steamapps', 'libraryfolders.vdf')
        if os.path.isfile(vdf):
            libs += [p.replace('\\\\', '\\') for p in re.findall(r'"path"\s+"([^"]+)"', ler(vdf))]
        libs.append(s)
    cand += [os.path.join(l, 'steamapps', 'common', 'Victoria 3', 'game') for l in libs]
    return next((os.path.normpath(c) for c in cand if c and os.path.isdir(os.path.join(c, 'common'))), None)


# tipo de nome -> pastas onde ele e definido
TIPOS = {
    'modificador': ['common/static_modifiers'], 'tipo de modificador': ['common/modifier_type_definitions'],
    'lei': ['common/laws'], 'predio': ['common/buildings'], 'metodo de producao': ['common/production_methods'],
    'tecnologia': ['common/technology'], 'diario': ['common/journal_entries'], 'decisao': ['common/decisions'],
    'cultura': ['common/cultures'], 'religiao': ['common/religions'], 'ideologia': ['common/ideologies'],
    'grupo de interesse': ['common/interest_groups'], 'mercadoria': ['common/goods'], 'pais': ['common/country_definitions'],
    'regiao estrategica': ['common/strategic_regions'], 'regiao geografica': ['common/geographic_regions'],
    'estado': ['map_data/state_regions'], 'companhia': ['common/company_types'], 'traco de estado': ['common/state_traits'],
    'modelo de personagem': ['common/character_templates'], 'tipo de pop': ['common/pop_types'],
    'instituicao': ['common/institutions'], 'traco de personagem': ['common/character_traits'],
    'partido': ['common/parties'], 'botao': ['common/scripted_buttons'], 'barra': ['common/scripted_progress_bars'],
    'emenda': ['common/amendments'],
}
PREFIXO = re.compile(r'^(?:TRY_)?(?:INJECT|REPLACE|REPLACE_OR_CREATE|INJECT_OR_CREATE):')


def chaves_loc(base, idioma):
    """chave -> (arquivo, linha) e lista de repetidas."""
    ach, rep = {}, []
    for f in arquivos(base, 'localization', idioma, ext='.yml') + arquivos(base, 'localization', 'replace', ext='.yml'):
        if not f.endswith(f'l_{idioma}.yml'):
            continue
        for i, l in enumerate(ler(f).split('\n'), 1):
            m = re.match(r'\s*([A-Za-z0-9_.\-\']+):\d*\s*"', l)
            if m and not l.lstrip().startswith('l_'):
                k = m.group(1)
                if k in ach and 'replace' not in f.replace(base, ''):
                    rep.append((k, f, i, ach[k]))
                ach[k] = (f, i)
    return ach, rep


def nomes(base, ignorar=()):
    """tipo -> conjunto de nomes definidos em 'base'. 'ignorar' = caminhos relativos trocados pelo mod."""
    saida = {}
    for tipo, pastas in TIPOS.items():
        s = saida[tipo] = set()
        for p in pastas:
            for f in arquivos(base, p):
                if os.path.relpath(f, base).replace('\\', '/').lower() in ignorar:
                    continue
                for n in analisar(ler(f))[0]:
                    if n.k and isinstance(n.v, list):
                        s.add(PREFIXO.sub('', n.k))
    al = saida['video'] = set()
    for f in arquivos(base, 'gfx/media_aliases'):
        al |= {n.k for n in analisar(ler(f))[0] if n.k}
    ev = saida['evento'] = set()
    for f in arquivos(base, 'events'):
        if os.path.relpath(f, base).replace('\\', '/').lower() not in ignorar:
            ev |= {n.k for n in analisar(ler(f))[0] if n.k and isinstance(n.v, list) and re.search(r'\.\d+$', n.k)}
    return saida


def nomes_do_jogo(mod_rel=()):
    """Le do jogo instalado; sem jogo (ex.: no GitHub) usa a lista guardada em nomes_do_jogo.json.gz."""
    jogo = achar_jogo()
    if jogo:
        d = nomes(jogo, mod_rel)
        d['texto'] = set(chaves_loc(jogo, 'english')[0])
        # imagens e videos do jogo base e do que vem com ele
        d['arquivo'] = {os.path.relpath(f, jogo).replace('\\', '/').lower() for f in
                        glob.glob(os.path.join(jogo, 'gfx', 'interface', '**', '*.dds'), recursive=True)}
        d['caminho'] = {os.path.relpath(f, jogo).replace('\\', '/').lower() for p in ('common', 'events', 'gui', 'map_data')
                        for f in arquivos(jogo, p) + arquivos(jogo, p, ext='.gui')}
        return d, jogo
    if os.path.isfile(NOMES):
        with gzip.open(NOMES, 'rt', encoding='utf-8') as f:
            d = {k: set(v) for k, v in json.load(f).items()}
        # evento vem como "id arquivo": tira os dos arquivos que o mod troca por inteiro
        d['evento'] = {e.split(' ', 1)[0] for e in d['evento'] if e.split(' ', 1)[1] not in mod_rel}
        return d, None
    sys.exit('Nao achei o Victoria 3 nem a lista de nomes. Defina VIC3_GAME com a pasta "game" do jogo.')
