"""Coleta diária de números dos canais (TikTok, Instagram, YouTube).

Uso: python3 relatorios/metricas/coletar.py [dias=7]

Sem credenciais no código: o proxy do ambiente injeta
  - graph.facebook.com  -> token da Meta (system user "Painel Cortes")
  - www.googleapis.com  -> chave da YouTube Data API (X-Goog-Api-Key)
  - api.cut.pro         -> chave do Cut.Pro
TikTok vem da página pública (yt-dlp).

Saídas (em relatorios/metricas/dados/):
  posts-AAAA-MM-DD.json       uma linha por post dos últimos N dias
  seguidores-AAAA-MM-DD.json  seguidores por canal e rede
"""
import json, os, subprocess, sys, time, datetime as dt, urllib.request, urllib.parse, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'dados')
BRT = dt.timezone(dt.timedelta(hours=-3))

CANAIS = {
    'Mente Próspera': dict(tt='menteprospera017', ig='17841461102433789', yt='UU3_8C2XJ1QWY2wnw8g8HaWg', ytc='UC3_8C2XJ1QWY2wnw8g8HaWg'),
    'Fora do Mapa':   dict(tt='fora.do.mapa84',   ig='17841453614720240', yt='UUh17N7XP5AChdGaAoErrqDw', ytc='UCh17N7XP5AChdGaAoErrqDw'),
    'Corte Seco':     dict(tt='corte.seco039',    ig='17841451917540820', yt='UUJiWbXp463hHjU_l4drdRNQ', ytc='UCJiWbXp463hHjU_l4drdRNQ'),
    'Modo Hype':      dict(tt=None,               ig='17841454776347353', yt='UUoL2iwQuK3vo-sAJFNY9Z1A', ytc='UCoL2iwQuK3vo-sAJFNY9Z1A'),
    'Casos de Crime': dict(tt='casosdecrimeof',   ig='17841420607051392', yt='UUy81o2ZJv_AinMAcfxTG5uA', ytc='UCy81o2ZJv_AinMAcfxTG5uA'),
    '@diogohrique':   dict(tt='diogohrique',      ig='17841426362891635', yt='UUfFw7WrQ9sdLE5Na-G-ma7w', ytc='UCfFw7WrQ9sdLE5Na-G-ma7w'),
}


def get(url, tries=3):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(url, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i < tries - 1:
                time.sleep(5 * (i + 1)); continue
            try:
                er = json.load(e).get('error', {})
            except Exception:
                er = {}
            # nunca imprimir o erro inteiro (pode conter detalhes do token)
            raise RuntimeError(f'{url.split("?")[0][:60]} -> HTTP {e.code} {er.get("code", "")}/{er.get("error_subcode", "")}')


def quando(ts):
    return dt.datetime.fromtimestamp(ts, BRT) if isinstance(ts, (int, float)) else \
        dt.datetime.fromisoformat(ts.replace('Z', '+00:00').replace('+0000', '+00:00')).astimezone(BRT)


# ---------- TikTok (público) ----------
def tiktok(canal, user, desde):
    r = subprocess.run(['yt-dlp', '--flat-playlist', '--playlist-end', '60', '-J', f'https://www.tiktok.com/@{user}'],
                       capture_output=True, text=True, timeout=600)
    if r.returncode:
        raise RuntimeError(f'yt-dlp {user}: {r.stderr.strip().splitlines()[-1][:120] if r.stderr else r.returncode}')
    d = json.loads(r.stdout)
    posts = []
    for x in d.get('entries') or []:
        t = quando(x['timestamp'])
        if t < desde:
            continue
        posts.append(dict(canal=canal, rede='tiktok', id=x['id'], quando=t.isoformat(), titulo=(x.get('title') or '')[:120],
                          views=x.get('view_count') or 0, likes=x.get('like_count') or 0, comentarios=x.get('comment_count') or 0,
                          duracao_s=x.get('duration')))
    seg = (d.get('channel_follower_count') or None)
    return posts, seg


# ---------- Instagram (Meta Graph) ----------
G = 'https://graph.facebook.com/v21.0/'


def instagram(canal, ig, desde):
    q = urllib.parse.urlencode(dict(fields='id,timestamp,caption,media_product_type,permalink', limit=50))
    lst = get(f'{G}{ig}/media?{q}').get('data', [])
    lst = [m for m in lst if quando(m['timestamp']) >= desde]

    def um(m):
        met = 'views,reach,saved,shares,likes,comments' + (',ig_reels_avg_watch_time' if m.get('media_product_type') == 'REELS' else '')
        try:
            ins = {v['name']: v['values'][0]['value'] for v in get(f'{G}{m["id"]}/insights?metric={met}').get('data', [])}
        except RuntimeError:
            ins = {}
        return dict(canal=canal, rede='instagram', id=m['id'], quando=quando(m['timestamp']).isoformat(),
                    titulo=(m.get('caption') or '').split('\n')[0][:120], tipo=m.get('media_product_type'),
                    link=m.get('permalink'), views=ins.get('views', 0), alcance=ins.get('reach'),
                    tempo_medio_s=round(ins['ig_reels_avg_watch_time'] / 1000, 1) if ins.get('ig_reels_avg_watch_time') else None,
                    salvos=ins.get('saved'), compart=ins.get('shares'), likes=ins.get('likes'), comentarios=ins.get('comments'))
    with ThreadPoolExecutor(6) as ex:
        posts = list(ex.map(um, lst))
    seg = get(f'{G}{ig}?fields=followers_count').get('followers_count')
    return posts, seg


# ---------- YouTube (Data API, chave injetada) ----------
Y = 'https://www.googleapis.com/youtube/v3/'


def youtube(canal, uploads, chan, desde):
    ids = [i['contentDetails']['videoId'] for i in
           get(f'{Y}playlistItems?part=contentDetails&maxResults=50&playlistId={uploads}').get('items', [])]
    posts = []
    if ids:
        for v in get(f'{Y}videos?part=snippet,statistics,contentDetails,status&id={",".join(ids)}').get('items', []):
            t = quando(v['snippet']['publishedAt'])
            if t < desde or v.get('status', {}).get('privacyStatus') != 'public':
                continue
            s = v['statistics']
            posts.append(dict(canal=canal, rede='youtube', id=v['id'], quando=t.isoformat(), titulo=v['snippet']['title'][:120],
                              views=int(s.get('viewCount', 0)), likes=int(s.get('likeCount', 0)),
                              comentarios=int(s.get('commentCount', 0))))
    st = get(f'{Y}channels?part=statistics&id={chan}')['items'][0]['statistics']
    return posts, int(st.get('subscriberCount', 0))


def main():
    dias = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    hoje = dt.datetime.now(BRT)
    desde = hoje - dt.timedelta(days=dias)
    os.makedirs(OUT, exist_ok=True)
    tarefas = []
    for canal, c in CANAIS.items():
        if c['tt']: tarefas.append((canal, 'tiktok', lambda c=c, k=canal: tiktok(k, c['tt'], desde)))
        tarefas.append((canal, 'instagram', lambda c=c, k=canal: instagram(k, c['ig'], desde)))
        tarefas.append((canal, 'youtube', lambda c=c, k=canal: youtube(k, c['yt'], c['ytc'], desde)))
    posts, seg, erros = [], {}, []

    def roda(t):
        canal, rede, f = t
        try:
            return canal, rede, f(), None
        except Exception as e:
            return canal, rede, None, str(e)[:160]
    with ThreadPoolExecutor(4) as ex:
        for canal, rede, res, err in ex.map(roda, tarefas):
            if err:
                erros.append(f'{canal}/{rede}: {err}'); continue
            p, s = res
            posts += p
            seg.setdefault(canal, {})[rede] = s
    # Seguidores do TikTok: a página pública não traz, o Cut.Pro traz (followers_count).
    try:
        req = urllib.request.Request('https://api.cut.pro/api/v1/connections?platform=tiktok&limit=50',
                                     headers={'X-Api-Key': 'injetada-pelo-proxy'})
        tt = {c['username']: c.get('followers_count') for c in json.load(urllib.request.urlopen(req, timeout=60))['connections']}
        for canal, c in CANAIS.items():
            if c['tt'] and tt.get(c['tt']) is not None:
                seg.setdefault(canal, {})['tiktok'] = tt[c['tt']]
    except Exception as e:
        erros.append(f'seguidores TikTok (Cut.Pro): {str(e)[:120]}')
    data = hoje.strftime('%Y-%m-%d')
    json.dump(posts, open(os.path.join(OUT, f'posts-{data}.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(seg, open(os.path.join(OUT, f'seguidores-{data}.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{len(posts)} posts de {dias} dias; seguidores de {len(seg)} canais -> {OUT}')
    for e in erros:
        print('FALHOU', e)


if __name__ == '__main__':
    main()
