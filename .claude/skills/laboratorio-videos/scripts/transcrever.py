"""Transcreve com tempo por palavra. Uso: transcrever.py VIDEO SAIDA.json [modelo] [threads] [inicio] [duracao]"""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
video, saida = sys.argv[1:3]
modelo = sys.argv[3] if len(sys.argv) > 3 else "small"
threads = int(sys.argv[4]) if len(sys.argv) > 4 else 4
ini = float(sys.argv[5]) if len(sys.argv) > 5 else 0
dur = ["-t", sys.argv[6]] if len(sys.argv) > 6 else []
pcm = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(ini), "-i", video, *dur,
                      "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
m = WhisperModel(modelo, device="cpu", compute_type="int8", cpu_threads=threads)
segs, _ = m.transcribe(audio, language="pt", word_timestamps=True, vad_filter=True, beam_size=5 if "turbo" in modelo else 1,
                       condition_on_previous_text=False)
out = [{"start": round(s.start + ini, 2), "end": round(s.end + ini, 2), "text": s.text.strip(),
        "words": [{"s": round(w.start + ini, 2), "e": round(w.end + ini, 2), "w": w.word.strip()} for w in s.words]} for s in segs]
json.dump(out, open(saida, "w"), ensure_ascii=False)
