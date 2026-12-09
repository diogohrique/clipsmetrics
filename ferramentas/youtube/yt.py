"""YouTube pessoal (@odiogohenrique) pela API oficial: login OAuth, upload e Analytics.

Login (uma vez por container; o token fica em /root/.segredos/yt_pessoal_tokens.json, fora do repo):
  python3 ferramentas/youtube/yt.py link            -> imprime o link de login (cliente OAuth "clips-metricas")
  python3 ferramentas/youtube/yt.py trocar '<url>'  -> recebe o endereço http://localhost/?code=... e salva o token
Upload:
  python3 ferramentas/youtube/yt.py subir arquivo.mp4 "Título #shorts" "Descrição" [--categoria 22] [--publicar-em 2026-12-10T12:00:00Z]
Analytics (últimos N dias):
  python3 ferramentas/youtube/yt.py analytics 7

Use youtube.googleapis.com / youtubeanalytics.googleapis.com: em www.googleapis.com o proxy injeta a chave da Data API.
"""
import base64, hashlib, json, os, secrets, sys, urllib.parse, urllib.request, datetime as dt

SEG = '/root/.segredos'
CLIENTE = f'{SEG}/google_client.json'
TOKENS = f'{SEG}/yt_pessoal_tokens.json'
PKCE = f'{SEG}/yt_pkce.json'
ESCOPOS = ['https://www.googleapis.com/auth/youtube.upload', 'https://www.googleapis.com/auth/youtube.readonly',
           'https://www.googleapis.com/auth/yt-analytics.readonly']


def _cli():
    c = json.load(open(CLIENTE))
    return c.get('installed') or c.get('web')


def _salva(p, d):
    os.makedirs(SEG, exist_ok=True)
    with open(p, 'w') as f:
        json.dump(d, f)
    os.chmod(p, 0o600)


def link():
    v = secrets.token_urlsafe(64)
    _salva(PKCE, {'v': v})
    ch = base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).rstrip(b'=').decode()
    q = dict(client_id=_cli()['client_id'], redirect_uri='http://localhost', response_type='code', scope=' '.join(ESCOPOS),
             access_type='offline', prompt='consent select_account', code_challenge=ch, code_challenge_method='S256')
    print('https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode(q))


def trocar(url):
    code = urllib.parse.parse_qs(urllib.parse.urlparse(url).query).get('code', [url])[0]
    c = _cli()
    d = urllib.parse.urlencode(dict(code=code, client_id=c['client_id'], client_secret=c['client_secret'],
                                    redirect_uri='http://localhost', grant_type='authorization_code',
                                    code_verifier=json.load(open(PKCE))['v'])).encode()
    t = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', d, timeout=30))
    _salva(TOKENS, {'refresh_token': t['refresh_token'], 'scope': t.get('scope')})
    os.remove(PKCE)
    ch = _get('https://youtube.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true')['items'][0]
    print('Conectado:', ch['snippet']['title'], ch['snippet'].get('customUrl'), '| inscritos:', ch['statistics'].get('subscriberCount'))


def token():
    c = _cli()
    d = urllib.parse.urlencode(dict(client_id=c['client_id'], client_secret=c['client_secret'],
                                    refresh_token=json.load(open(TOKENS))['refresh_token'], grant_type='refresh_token')).encode()
    return json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', d, timeout=30))['access_token']


def _get(url, at=None):
    r = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + (at or token())})
    return json.load(urllib.request.urlopen(r, timeout=60))


def subir(arquivo, titulo, descricao, categoria='22', publicar_em=None, tags=None):
    at = token()
    status = {'privacyStatus': 'private' if publicar_em else 'public', 'selfDeclaredMadeForKids': False}
    if publicar_em:
        status['publishAt'] = publicar_em
    meta = {'snippet': {'title': titulo[:100], 'description': descricao, 'categoryId': str(categoria), 'tags': tags or []},
            'status': status}
    r = urllib.request.urlopen(urllib.request.Request(
        'https://youtube.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
        data=json.dumps(meta).encode(), method='POST',
        headers={'Authorization': 'Bearer ' + at, 'Content-Type': 'application/json; charset=UTF-8',
                 'X-Upload-Content-Type': 'video/*', 'X-Upload-Content-Length': str(os.path.getsize(arquivo))}), timeout=60)
    destino = r.headers['Location']
    with open(arquivo, 'rb') as f:
        v = json.load(urllib.request.urlopen(urllib.request.Request(destino, data=f.read(), method='PUT',
                                                                     headers={'Content-Type': 'video/*'}), timeout=1800))
    print('Enviado: https://youtube.com/shorts/' + v['id'], '| status:', v['status'].get('privacyStatus'), v['status'].get('publishAt', ''))
    return v


def analytics(dias=7):
    at = token()
    fim = dt.date.today()
    q = urllib.parse.urlencode(dict(ids='channel==MINE', startDate=str(fim - dt.timedelta(days=int(dias))), endDate=str(fim),
                                    metrics='views,estimatedMinutesWatched,averageViewPercentage,averageViewDuration,subscribersGained,subscribersLost'))
    return _get('https://youtubeanalytics.googleapis.com/v2/reports?' + q, at)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'link':
        link()
    elif a[0] == 'trocar':
        trocar(a[1])
    elif a[0] == 'subir':
        kw = {}
        if '--categoria' in a:
            kw['categoria'] = a[a.index('--categoria') + 1]
        if '--publicar-em' in a:
            kw['publicar_em'] = a[a.index('--publicar-em') + 1]
        subir(a[1], a[2], a[3], **kw)
    elif a[0] == 'analytics':
        print(json.dumps(analytics(a[1] if len(a) > 1 else 7), indent=1))
