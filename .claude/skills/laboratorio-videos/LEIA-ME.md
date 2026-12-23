# Instalar no computador de casa

Testado só em Linux. Em Windows e Mac os passos abaixo devem funcionar, mas ainda não foram rodados lá.

## 1. Programas
- **Python 3.12**, **Node.js 18 ou mais novo**, **ffmpeg** e **curl** (o curl já vem no Windows 10/11 e no Mac).
  - Windows (PowerShell): `winget install Python.Python.3.12 OpenJS.NodeJS.LTS Gyan.FFmpeg Git.Git`
    (o Git traz o *Git Bash*, necessário para rodar `scripts/folha.sh`, que monta a folha de quadros para conferir o vídeo)
  - Mac (Homebrew): `brew install python@3.12 node ffmpeg-full`
- Feche e abra o terminal e confira: `python --version`, `node -v`, `ffmpeg -version`.

## 2. Bibliotecas do Python (cortes, transcrição e mixagem)
Entre nesta pasta e rode:
- Windows: `python -m venv venv` e depois `venv\Scripts\activate`
- Mac/Linux: `python3.12 -m venv venv && source venv/bin/activate`
- Depois: `pip install -U -r requirements.txt`
- Efeitos sonoros novos (opcional; os sons de `animacao/sons/` já vêm prontos): `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`

Na primeira transcrição o faster-whisper baixa o modelo (o `large-v3-turbo` tem ~1,6 GB).

## 3. Animação (vídeos desenhados por código)
Dentro da pasta `animacao`:
- `npm install` (instala o playwright que está no `package.json`)
- `npx playwright install chromium`

O `animacao/package.json` marca os scripts como CommonJS. Não apague: sem ele, se a pasta estiver dentro de um projeto com `"type": "module"`, o `animar.js` quebra com "require is not defined".

## 4. Chave da narração (Gemini, grátis)
1. Crie em https://aistudio.google.com/apikey (sem ativar faturamento).
2. Guarde na variável de ambiente `GEMINI_API_KEY`:
   - Windows: `setx GEMINI_API_KEY "sua-chave"` e abra um terminal novo
   - Mac/Linux: coloque `export GEMINI_API_KEY="sua-chave"` no `~/.zshrc` ou `~/.bashrc`
3. Nunca escreva a chave dentro destes arquivos nem mande no chat.

## 5. Testar
- Cortes: `python scripts/baixar.py LINK_DE_UM_VIDEO_SEU videos`
- Narração: `python scripts/narrar.py roteiros/cidades_altas.txt narracao.wav`
- Animação (só 3 quadros, rápido): `node animacao/animar.js animacao/cenas/top5_ar.js animacao/narracoes/top5_ar.flac animacao/cenas/top5_ar.palavras.json 0 teste.mp4 --quadros 1,20,50`
- Vídeo completo do Top 5: comandos no fim do `SKILL.md`.

## 6. Usar com o Claude
Copie esta pasta para `.claude/skills/laboratorio-videos/` (na sua pasta de usuário, ou dentro do projeto). O passo a passo que o Claude segue está no `SKILL.md`.
