"""Envia o mod para a pagina da Steam. Funciona para o dono e para os coautores da pagina.

  python ferramentas/publicar.py              confere, mostra o que vai e pergunta antes de enviar
  python ferramentas/publicar.py --conferir   so confere, nao envia nada

So envia o que ja esta na branch main do GitHub. Titulo, descricao, capa e imagens da pagina nao mudam.
"""
import ctypes as C, glob, json, os, re, shutil, subprocess, sys, tarfile, tempfile, time
from pdx import PASTAS_DO_MOD, RAIZ, achar_jogo, ler

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ITEM, APP = 3853366752, 529340
ERROS = {2: 'falha geral da Steam, tente de novo', 8: 'a Steam recusou algum dado', 9: 'a Steam não achou a página do mod',
         15: 'sua conta não é coautora da página. O dono precisa adicionar você como coautor lá',
         16: 'a Steam demorou demais, tente de novo', 25: 'arquivo grande demais'}


def achar_git():
    g = shutil.which('git')
    if not g:  # o GitHub Desktop traz o proprio git
        a = sorted(glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\GitHubDesktop\app-*\resources\app\git\cmd\git.exe')))
        g = a[-1] if a else sys.exit('Não achei o git. Instale o GitHub Desktop.')
    return g


GIT = achar_git()


def git(*a, ok=False):
    r = subprocess.run([GIT, '-C', RAIZ, *a], capture_output=True, text=True, encoding='utf-8')
    if r.returncode and not ok:
        sys.exit('Erro do git: ' + r.stderr.strip())
    return r.stdout.strip()


def conferir():
    falhas = []
    if git('branch', '--show-current') != 'main':
        falhas.append('você não está na branch main. No GitHub Desktop: Current branch > main')
    git('fetch', '-q', 'origin', 'main')
    if git('status', '--porcelain'):
        falhas.append('há mudanças que ainda não foram para o GitHub')
    if git('rev-parse', 'HEAD') != git('rev-parse', 'origin/main'):
        falhas.append('seu PC e o GitHub estão diferentes. No GitHub Desktop: Pull (ou envie o que falta)')
    if subprocess.run([sys.executable, os.path.join(RAIZ, 'ferramentas', 'verificar.py')], capture_output=True).returncode:
        falhas.append('o teste achou problemas. Abra testar.cmd')
    versao = json.loads(ler(os.path.join(RAIZ, '.metadata', 'metadata.json')))['version']
    m = re.search(rf'^## {re.escape(versao)}\s*\n(.*?)(?=^## |\Z)', ler(os.path.join(RAIZ, 'NOVIDADES.md')), re.M | re.S)
    nota = m.group(1).strip() if m else ''
    if len(nota) < 20:
        falhas.append(f'falta escrever a parte "## {versao}" em NOVIDADES.md')
    if 'Ainda não foi para a Steam' in nota:
        falhas.append('tire a linha "Ainda não foi para a Steam" de NOVIDADES.md')
    if len(nota) > 7900:
        falhas.append('a nota da versão está longa demais (máximo 7900 letras)')
    if git('tag', '-l', 'v' + versao) or git('ls-remote', '--tags', 'origin', 'refs/tags/v' + versao):
        falhas.append(f'a versão {versao} já foi enviada. Suba o número em .metadata/metadata.json')
    return versao, nota.replace('*English*', 'English'), falhas


def montar(pasta):
    """copia limpa, so com os arquivos do jogo, tirada do git"""
    tar = os.path.join(pasta, 'mod.tar')
    git('archive', '--format=tar', '-o', tar, 'HEAD', *PASTAS_DO_MOD)
    destino = os.path.join(pasta, 'mod')
    with tarfile.open(tar) as t:
        t.extractall(destino, filter='data')
    os.remove(tar)
    arq = [f for f in glob.glob(os.path.join(destino, '**', '*'), recursive=True, include_hidden=True) if os.path.isfile(f)]
    return destino, len(arq), sum(map(os.path.getsize, arq))


def abrir_steam(jogo):
    dll = os.path.join(os.path.dirname(jogo), 'binaries', 'steam_api64.dll')
    with open(dll, 'rb') as h:
        b = h.read()
    os.environ['SteamAppId'] = os.environ['SteamGameId'] = str(APP)
    s = C.CDLL(dll)
    s.SteamAPI_Init.restype = C.c_bool
    if not s.SteamAPI_Init():
        sys.exit('A Steam não respondeu. Abra a Steam, entre na sua conta e tente de novo.')
    def pega(n):
        f = getattr(s, re.search(rb'SteamAPI_%s_v\d+' % n, b).group().decode())
        f.restype = C.c_void_p
        return C.c_void_p(f())
    return s, pega(b'SteamUGC'), pega(b'SteamUtils')


def enviar(s, ugc, ut, pasta, nota):
    s.SteamAPI_ISteamUGC_StartItemUpdate.restype = C.c_uint64
    h = C.c_uint64(s.SteamAPI_ISteamUGC_StartItemUpdate(ugc, C.c_uint32(APP), C.c_uint64(ITEM)))
    s.SteamAPI_ISteamUGC_SetItemContent.restype = C.c_bool
    if not s.SteamAPI_ISteamUGC_SetItemContent(ugc, h, pasta.encode('utf-8')):
        sys.exit('A Steam não aceitou a pasta do mod.')
    s.SteamAPI_ISteamUGC_SubmitItemUpdate.restype = C.c_uint64
    call = C.c_uint64(s.SteamAPI_ISteamUGC_SubmitItemUpdate(ugc, h, nota.encode('utf-8')))

    class R(C.Structure):
        _pack_ = 8
        _fields_ = [('r', C.c_int), ('legal', C.c_bool), ('id', C.c_uint64)]
    s.SteamAPI_ISteamUtils_IsAPICallCompleted.restype = s.SteamAPI_ISteamUtils_GetAPICallResult.restype = C.c_bool
    f, t = C.c_bool(), time.time()
    while not s.SteamAPI_ISteamUtils_IsAPICallCompleted(ut, call, C.byref(f)):
        s.SteamAPI_RunCallbacks()
        time.sleep(.5)
        print('.', end='', flush=True)
        if time.time() - t > 1800:
            sys.exit('\nDemorou mais de 30 minutos. Confira a página do mod antes de tentar de novo.')
    r = R()
    ok = s.SteamAPI_ISteamUtils_GetAPICallResult(ut, call, C.byref(r), C.sizeof(r), 3404, C.byref(f))
    print()
    return r.r if ok else 0


def main():
    jogo = achar_jogo() or sys.exit('Precisa do Victoria 3 instalado.')
    print('Conferindo...')
    versao, nota, falhas = conferir()
    if falhas:
        sys.exit('\nNADA FOI ENVIADO. Falta arrumar:\n- ' + '\n- '.join(falhas))
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        pasta, n, tam = montar(tmp)
        print(f'\nVersão {versao}: {n} arquivos, {tam / 1e6:.0f} MB\n\n--- nota para a Steam ---\n{nota}\n-------------------------\n')
        if '--conferir' in sys.argv:
            return print('Tudo certo. Só conferi, nada foi enviado.')
        if input('Enviar para a Steam agora? Digite sim: ').strip().lower() != 'sim':
            return print('Nada foi enviado.')
        s, ugc, ut = abrir_steam(jogo)
        r = enviar(s, ugc, ut, pasta, nota)
        s.SteamAPI_Shutdown()
    if r != 1:
        sys.exit(f'FALHOU (código {r}): {ERROS.get(r, "erro da Steam")}')
    git('tag', 'v' + versao)
    git('push', '-q', 'origin', 'v' + versao, ok=True)
    print(f'ENVIADO! https://steamcommunity.com/sharedfiles/filedetails/?id={ITEM}')


main()
