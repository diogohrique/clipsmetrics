"""Narra um roteiro com a voz oficial (Puck, estilo narrador) pela API gratuita do Gemini.
Uso: python narrar.py ROTEIRO.txt SAIDA.wav
A chave vai pelo ambiente: segredo de rede no cabecalho x-goog-api-key, ou variavel GEMINI_API_KEY."""
import base64, json, os, re, subprocess, sys, time
import os
MODELO, VOZ = os.environ.get("TTS_MODELO", "gemini-3.1-flash-tts-preview"), os.environ.get("TTS_VOZ", "Puck")
ESTILO = ("Leia em português do Brasil como narrador de vídeo curto de curiosidades: ritmo rápido e "
          "contínuo, sem pausas longas, tom natural de conversa, animado:\n\n")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent"

def narrar(texto, saida):
    corpo = json.dumps({"contents": [{"parts": [{"text": ESTILO + texto}]}], "generationConfig": {
        "responseModalities": ["AUDIO"],
        "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOZ}}}}})
    cmd = ["curl", "-s", "-m", "170", "-H", "Content-Type: application/json", "--data-binary", "@-", URL]
    entrada = corpo
    if os.environ.get("GEMINI_API_KEY"):
        cab = saida + ".cab"
        with open(os.open(cab, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
            f.write("x-goog-api-key: " + os.environ["GEMINI_API_KEY"])
        cmd[1:1] = ["-H", "@" + cab]
    try:
        for tentativa in range(2):
            r = json.loads(subprocess.run(cmd, input=entrada, capture_output=True, text=True).stdout or "{}")
            if r.get("error", {}).get("code") == 429 and tentativa == 0:
                print("limite por minuto, esperando 60 s"); time.sleep(60); continue
            break
    finally:
        if os.environ.get("GEMINI_API_KEY"): os.remove(cab)
    if "candidates" not in r: sys.exit("Falhou: " + r.get("error", {}).get("message", "sem resposta")[:300])
    p = r["candidates"][0]["content"]["parts"][0]["inlineData"]
    taxa = re.search(r"rate=(\d+)", p["mimeType"])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", taxa[1] if taxa else "24000", "-ac", "1",
                    "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", saida], input=base64.b64decode(p["data"]), check=True)
if __name__ == "__main__":
    narrar(open(sys.argv[1], encoding="utf-8").read().strip(), sys.argv[2]); print("ok", sys.argv[2])
