"""Acesso ao Google Drive do usuário (OAuth).

Credenciais fora do repositório: /root/.segredos/google_client.json e drive_tokens.json
(se o container for trocado, refazer o login: ver o README da pasta metricas).
Uso:
  python3 drive_api.py ls <pastaId>
  python3 drive_api.py baixar <arquivoId> <destino>
"""
import json, sys, urllib.parse, urllib.request

SEG = '/root/.segredos'
API = 'https://content.googleapis.com/drive/v3/'  # www.googleapis.com recebe a chave de API do proxy e dá 403


def token():
    c = list(json.load(open(f'{SEG}/google_client.json')).values())[0]
    rt = json.load(open(f'{SEG}/drive_tokens.json'))['refresh_token']
    d = urllib.parse.urlencode(dict(client_id=c['client_id'], client_secret=c['client_secret'],
                                    refresh_token=rt, grant_type='refresh_token')).encode()
    return json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', d, timeout=30))['access_token']


def _req(url, at, method='GET', body=None):
    h = {'Authorization': 'Bearer ' + at}
    if body is not None:
        h['Content-Type'] = 'application/json'
        body = json.dumps(body).encode()
    return urllib.request.urlopen(urllib.request.Request(url, data=body, headers=h, method=method), timeout=120)


def ls(pasta, at=None):
    at = at or token()
    q = urllib.parse.urlencode(dict(q=f"'{pasta}' in parents and trashed=false", pageSize=200,
                                    fields='files(id,name,mimeType,size,createdTime)', orderBy='createdTime desc'))
    return json.load(_req(API + 'files?' + q, at))['files']


def baixar(fid, destino, at=None):
    at = at or token()
    with _req(API + f'files/{fid}?alt=media', at) as r, open(destino, 'wb') as f:
        while True:
            b = r.read(1 << 20)
            if not b:
                break
            f.write(b)
    return destino


def subir(caminho, pasta, nome, mime='video/mp4', at=None):
    """Upload resumable para a pasta do Drive."""
    import os
    at = at or token()
    meta = {'name': nome, 'parents': [pasta]}
    r = urllib.request.urlopen(urllib.request.Request(
        'https://content.googleapis.com/upload/drive/v3/files?uploadType=resumable', data=json.dumps(meta).encode(),
        headers={'Authorization': 'Bearer ' + at, 'Content-Type': 'application/json',
                 'X-Upload-Content-Type': mime, 'X-Upload-Content-Length': str(os.path.getsize(caminho))}, method='POST'))
    url = r.headers['Location']
    with open(caminho, 'rb') as f:
        r = urllib.request.urlopen(urllib.request.Request(url, data=f.read(), headers={'Content-Type': mime}, method='PUT'), timeout=600)
    return json.load(r)


if __name__ == '__main__':
    if sys.argv[1] == 'ls':
        for f in ls(sys.argv[2]):
            print(f['id'], f['mimeType'].split('.')[-1][:12], f.get('size', ''), f['name'])
    elif sys.argv[1] == 'baixar':
        print(baixar(sys.argv[2], sys.argv[3]))
