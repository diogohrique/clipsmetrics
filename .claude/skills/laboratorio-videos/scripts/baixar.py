"""Baixa um video longo em ate 1080p, pronto para a skill. Uso: baixar.py LINK [PASTA] [INICIO-FIM]
Ex.: baixar.py https://youtu.be/XXXX videos 10:00-40:00
Precisa de ffmpeg e node no computador e de: pip install -U "yt-dlp[default]"
Use so com video seu ou que voce tenha direito de usar."""
import sys, os, re, shutil, json, subprocess
import yt_dlp
from yt_dlp.utils import download_range_func, parse_duration, DownloadError
if len(sys.argv) < 2: sys.exit(__doc__)
link = sys.argv[1]; pasta = sys.argv[2] if len(sys.argv) > 2 else "videos"; os.makedirs(pasta, exist_ok=True)
if not re.match(r"https?://", link): sys.exit("ERRO: passe um link completo, com https://")
for p in ("ffmpeg", "node"):
    if not shutil.which(p): sys.exit(f"ERRO: falta instalar o {p}")
o = {"format": "bv*[height<=1080]+ba/b[height<=1080]/b", "format_sort": ["res:1080", "vcodec:h264", "acodec:m4a"], "merge_output_format": "mp4",
     "outtmpl": os.path.join(pasta, "%(title).60B [%(id)s].%(ext)s"), "restrictfilenames": True, "noplaylist": True, "retries": 5,
     "concurrent_fragment_downloads": 4, "js_runtimes": {"node": {}}, "quiet": True, "noprogress": not sys.stdout.isatty(), "no_warnings": True}
if len(sys.argv) > 3:
    a, b = (parse_duration(x) for x in sys.argv[3].split("-")); o["download_ranges"] = download_range_func(None, [(a, b)]); o["force_keyframes_at_cuts"] = True
try:
    with yt_dlp.YoutubeDL(o) as y: i = y.extract_info(link)
except DownloadError as e:
    m = str(e)
    if "not a bot" in m or "HTTP Error 429" in m: sys.exit("BLOQUEADO: o YouTube recusou esta rede. Comum em servidor na nuvem; rode no seu computador de casa.")
    if "NOT_FOUND" in m or "unavailable" in m.lower(): sys.exit("ERRO: video nao encontrado, apagado ou expirado.")
    if "rivate video" in m or "members-only" in m: sys.exit("ERRO: video privado ou so para membros.")
    sys.exit("ERRO: "+m[:300]+"\nTente atualizar: pip install -U \"yt-dlp[default]\"")
arq = i["requested_downloads"][0]["filepath"]
s = json.loads(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_type,codec_name,height:format=duration","-of","json",arq],capture_output=True,text=True).stdout)
tipos = {x["codec_type"] for x in s["streams"]}
if not {"video","audio"} <= tipos: sys.exit(f"ERRO: arquivo sem {'audio' if 'video' in tipos else 'video'}: {arq}")
print(json.dumps({"arquivo": os.path.abspath(arq), "titulo": i.get("title"), "canal": i.get("uploader"), "licenca": i.get("license"), "duracao_s": round(float(s["format"]["duration"])),
                  "altura": next(x["height"] for x in s["streams"] if x["codec_type"] == "video")}, ensure_ascii=False))
