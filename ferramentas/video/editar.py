"""Edição no estilo aprovado do @diogohrique (referência: "12 - Se voce e jovem - v2 - APROVADO.mp4").

Estilo:
  - Título (padrão "deslizante", pedido em 09/12, copiado da referência Drive 0-Referencias/420fe98e…mp4):
    Montserrat Bold em MAIÚSCULAS (pedido em 09/12; --titulo-minusculas desliga), preto em caixas brancas justas,
    barra vermelha atrás; cada linha sai de dentro da barra para a direita em ~1 s com desaceleração e volta
    para dentro antes de sumir (padrão: some aos 10 s).
    O estilo antigo (maiúsculas, caixas maiores, wipe) continua em --titulo-estilo caixa.
  - Legenda karaokê ~78% da altura: 1 a 3 palavras em maiúsculas, branco com contorno preto,
    palavra atual em vermelho (#E10600). Quebra em pontuação e pausas.
  - Barra de progresso vermelha crescendo no rodapé.
  - Cortes: não há padrão; seguem o pedido de cada vídeo (a We Pink teve só o fim cortado, a pedido).
    Qualidade original (HEVC 10 bits, HDR HLG, 60 fps).

Uso:
  1) transcrever:  python3 ferramentas/video/editar.py transcrever bruto.mov palavras.json
  2) legendar:     python3 ferramentas/video/editar.py legendar palavras.json leg.ass \
                       --titulo "A We Pink inaugura nesta|quinta-feira, 10/12,|no centro de Caruaru" \
                       --fim 31.0 [--titulo-ate 5] [--largura 2160 --altura 3840] [--troca kiosk,=quiosque,]
  3) renderizar:   python3 ferramentas/video/editar.py renderizar bruto.mov leg.ass saida.mp4 --fim 31.0

Precisa: ffmpeg (libx265, libass), fontes Inter e Montserrat (apt-get install fonts-montserrat), Pillow, e para transcrever: pip install faster-whisper.
Em 4K/60 com 4 núcleos a renderização leva ~10 min por 30 s de vídeo.
"""
import argparse, json, re, subprocess

VERMELHO = '&H0006E1&'


def transcrever(a):
    import numpy as np, wave, tempfile, os
    from faster_whisper import WhisperModel
    wav = os.path.join(tempfile.mkdtemp(), 'aud.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.video, '-ac', '1', '-ar', '16000', wav], check=True)
    with wave.open(wav) as w:  # passa array (o av do faster-whisper falha com alguns .mov)
        audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    seg, _ = WhisperModel('medium', device='cpu', compute_type='int8').transcribe(audio, language='pt', word_timestamps=True)
    palavras = [dict(w=x.word.strip(), s=round(x.start, 2), e=round(x.end, 2)) for s in seg for x in s.words]
    json.dump(palavras, open(a.saida, 'w'), ensure_ascii=False, indent=1)
    print(' '.join(p['w'] for p in palavras))


def t(x):
    x = max(0, x)
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"


def titulo_deslizante(linhas, a):
    """Título no estilo da referência @veiculosrecife (Reel DgusR40K3z0), medido quadro a quadro em 720x1280:
    Montserrat Bold ~29,5 px em caixa normal, texto preto em caixas brancas (padding 8 px, altura 34, passo 36,5),
    barra vermelha #D00000 de 40x128 px atrás das caixas, aparecendo 16 px à esquerda e acima/abaixo.
    Entrada: cada caixa sai de dentro da barra para a direita em ~0,95 s com desaceleração (ease-out quadrático),
    linhas defasadas (0,02 / 0,16 / 0,22 s). Saída: o inverso, terminando em --titulo-ate."""
    from PIL import ImageFont
    s = a.largura / 720
    fonte = '/usr/share/fonts/opentype/montserrat/Montserrat-Bold.otf'
    tam = 29.5 * s
    ft = ImageFont.truetype(fonte, round(tam))
    # o libass dimensiona a fonte pela altura winAscent+winDescent (Montserrat Bold: 1109+270 de 1000),
    # então \\fs precisa ser maior para o "em" ficar em `tam`; maiúsculas (700) começam 4 px abaixo do topo da caixa
    WA, WD, CAP = 1109, 270, 700
    fs_ass = tam * (WA + WD) / 1000
    dy_txt = 4 * s - (WA - CAP) / 1000 * tam + a.titulo_dy * s
    bx, by0, passo, bh, pad = 158 * s, 202 * s + 10 * s, 36.5 * s, 34 * s, 8 * s
    by0 = a.altura * (212 / 1280)
    caixas = []
    if a.titulo_maiusculas:
        linhas = [l.upper() for l in linhas]
    for i, l in enumerate(linhas):
        b = ft.getbbox(l)
        caixas.append(dict(txt=l, w=(b[2] - b[0]) + 2 * pad, ink0=b[0], y=by0 + i * passo))
    vermelho = '&H0000D0&'
    bar_y0, bar_y1 = by0 - 10 * s, caixas[-1]['y'] + bh + 8 * s
    ev = [f"Dialogue: 3,{t(0)},{t(a.titulo_ate)},Bar,,0,0,0,,{{\\an7\\pos({142 * s:.0f},{bar_y0:.0f})\\fad(0,120)\\c{vermelho}\\p1}}"
          f"m 0 0 l {40 * s:.0f} 0 {40 * s:.0f} {bar_y1 - bar_y0:.0f} 0 {bar_y1 - bar_y0:.0f}{{\\p0}}"]
    ini, fim_in = [0.017, 0.16, 0.22], 0.97
    fps = 60
    sai0 = a.titulo_ate - 0.65
    clip = f"\\clip({bx:.0f},0,{a.largura},{a.altura})"
    def quadro(c, i, x, t0, t1):
        y = c['y']
        tx = x + pad - c['ink0']
        # caixa (layer 4) e texto (layer 5); o texto fica 4 px abaixo do topo da caixa até a altura das maiúsculas
        return [f"Dialogue: 4,{t(t0)},{t(t1)},Box,,0,0,0,,{{\\an7\\pos({x:.1f},{y:.1f}){clip}\\p1}}m 0 0 l {c['w']:.0f} 0 {c['w']:.0f} {bh:.0f} 0 {bh:.0f}{{\\p0}}",
                f"Dialogue: 5,{t(t0)},{t(t1)},TitD,,0,0,0,,{{\\an7\\fs{fs_ass:.1f}\\pos({tx:.1f},{y + dy_txt:.1f}){clip}}}{c['txt']}"]
    for i, c in enumerate(caixas):
        st = ini[min(i, 2)] + max(0, i - 2) * 0.06
        dur = fim_in - st
        n = int(dur * fps) + 1
        for f in range(n):
            t0 = st + f / fps
            p = 1 - (1 - min(1, (f / fps) / dur)) ** 2
            ev += quadro(c, i, bx - c['w'] + p * c['w'], t0, t0 + 1 / fps)
        ev += quadro(c, i, bx, fim_in, sai0 + 0.06 * (len(caixas) - 1 - i))
        so = sai0 + 0.06 * (len(caixas) - 1 - i)
        dur_out = a.titulo_ate - 0.05 - so
        for f in range(int(dur_out * fps) + 1):
            t0 = so + f / fps
            p = min(1, (f / fps) / dur_out) ** 2
            ev += quadro(c, i, bx - p * c['w'], t0, t0 + 1 / fps)
    return ev


def legendar(a):
    W = json.load(open(a.palavras))
    k = a.largura / 1080  # tamanhos medidos na referência de 1080 px
    trocas = dict(x.split('=', 1) for x in a.troca)
    for w in W:
        w['w'] = trocas.get(w['w'], w['w'])
        if w['e'] - w['s'] < 0.15:
            w['e'] = w['s'] + 0.3
    if W and W[0]['e'] - W[0]['s'] > 0.8:  # whisper costuma esticar a 1a palavra sobre o silêncio
        W[0]['s'] = W[0]['e'] - 0.5
    M = []  # nomes de marca de 2 palavras ficam juntos (ex.: "We Pink")
    for w in W:
        if M and f"{M[-1]['w']} {w['w']}".rstrip('.,?!').lower() in [x.lower() for x in a.junta]:
            M[-1] = dict(w=M[-1]['w'] + ' ' + w['w'], s=M[-1]['s'], e=w['e'])
        else:
            M.append(dict(w))
    W = [w for w in M if w['s'] < a.fim]

    H = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {a.largura}
PlayResY: {a.altura}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Tit,Inter,{81 * k:.0f},&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,{14 * k:.0f},0,7,0,0,0,1
Style: Cap,Inter ExtraBold,{84 * k:.0f},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,{6.5 * k:.0f},0,5,0,0,0,1
Style: TitD,Montserrat Bold,10,&H00000000,&H00000000,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: Box,Inter,10,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: Bar,Inter,10,{VERMELHO},{VERMELHO},&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    linhas = [l for l in a.titulo.split('|') if l] if a.titulo else []
    if linhas and a.titulo_estilo == 'caixa':
        X0, Y0, LH = 150 * k, 215 * k, 131 * k
        for i, l in enumerate(linhas):
            ev.append(f"Dialogue: 2,{t(0)},{t(a.titulo_ate)},Tit,,0,0,0,,{{\\pos({X0:.0f},{Y0 + i * LH:.0f})\\fad(0,250)"
                      f"\\clip(0,0,{X0:.0f},{a.altura})\\t(0,450,0.6,\\clip(0,0,{a.largura},{a.altura}))}}{l.upper()}")
        bh = LH * (len(linhas) - 1) + 105 * k
        ev.append(f"Dialogue: 3,{t(0)},{t(a.titulo_ate)},Bar,,0,0,0,,{{\\pos({107 * k:.0f},{Y0 - 13 * k:.0f})\\fad(0,250)\\p1}}"
                  f"m 0 0 l {30 * k:.0f} 0 {30 * k:.0f} {bh:.0f} 0 {bh:.0f}{{\\p0}}")
    elif linhas:
        ev += titulo_deslizante(linhas, a)
    bar = 20 * k
    ev.append(f"Dialogue: 4,{t(0)},{t(a.fim)},Bar,,0,0,0,,{{\\pos(0,{a.altura - bar:.0f})\\fscx0\\t(0,{int(a.fim * 1000)},\\fscx100)\\p1}}"
              f"m 0 0 l {a.largura} 0 {a.largura} {bar:.0f} 0 {bar:.0f}{{\\p0}}")
    grupos, cur = [], []
    for w in W:
        if cur and (len(cur) >= 3 or w['s'] - cur[-1]['e'] > 0.35):
            grupos.append(cur); cur = []
        cur.append(w)
        if re.search(r'[.,?!]$', w['w']):
            grupos.append(cur); cur = []
    if cur:
        grupos.append(cur)
    y = a.altura * 0.78
    for gi, g in enumerate(grupos):
        prox = grupos[gi + 1][0]['s'] if gi + 1 < len(grupos) else a.fim
        for i, w in enumerate(g):
            fim = g[i + 1]['s'] if i + 1 < len(g) else min(w['e'] + 0.25, prox, a.fim)
            txt = ' '.join(f"{{\\c{VERMELHO}}}{x['w'].upper()}{{\\c&HFFFFFF&}}" if j == i else x['w'].upper() for j, x in enumerate(g))
            ev.append(f"Dialogue: 1,{t(w['s'])},{t(fim)},Cap,,0,0,0,,{{\\pos({a.largura / 2:.0f},{y:.0f})}}{txt}")
    open(a.saida, 'w').write(H + '\n'.join(ev) + '\n')
    print(f'{a.saida}: {len(grupos)} blocos de legenda, título {len(linhas)} linhas')


def renderizar(a):
    cmd = ['ffmpeg', '-v', 'error', '-stats', '-y', '-i', a.video] + (['-t', str(a.fim)] if a.fim else []) + [
        '-map', '0:v:0', '-map', '0:a:0', '-vf', f'ass={a.ass},format=yuv420p10le',
        '-c:v', 'libx265', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p10le',
        '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:log-level=error',
        '-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc', '-color_range', 'tv',
        '-tag:v', 'hvc1', '-c:a', 'copy', '-movflags', '+faststart', a.saida]
    # Fonte SDR (8 bits, BT.709)? Troque por: -c:v libx264 -crf 16 -pix_fmt yuv420p e tire os parâmetros de cor.
    subprocess.run(cmd, check=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest='cmd', required=True)
    x = s.add_parser('transcrever'); x.add_argument('video'); x.add_argument('saida'); x.set_defaults(f=transcrever)
    x = s.add_parser('legendar'); x.add_argument('palavras'); x.add_argument('saida')
    x.add_argument('--titulo', default=''); x.add_argument('--titulo-ate', type=float, default=10.0)
    x.add_argument('--titulo-minusculas', dest='titulo_maiusculas', action='store_false', help='mantém maiúsculas/minúsculas como digitado')
    x.add_argument('--titulo-estilo', choices=['deslizante', 'caixa'], default='deslizante')
    x.add_argument('--titulo-dy', type=float, default=0.0, help='ajuste vertical do texto dentro da caixa (px na escala 720)')
    x.add_argument('--fim', type=float, required=True)
    x.add_argument('--largura', type=int, default=2160); x.add_argument('--altura', type=int, default=3840)
    x.add_argument('--troca', action='append', default=[], help='palavra=substituta (ex.: kiosk,=quiosque,)')
    x.add_argument('--junta', action='append', default=['we pink'], help='marcas de 2 palavras que não quebram')
    x.set_defaults(f=legendar)
    x = s.add_parser('renderizar'); x.add_argument('video'); x.add_argument('ass'); x.add_argument('saida')
    x.add_argument('--fim', type=float); x.set_defaults(f=renderizar)
    a = p.parse_args(); a.f(a)
