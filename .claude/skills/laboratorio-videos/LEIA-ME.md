# Instalar no computador de casa

1. Instale **Python 3.12**, **Node.js** e **ffmpeg**.
   - Windows (PowerShell): `winget install Python.Python.3.12 OpenJS.NodeJS.LTS Gyan.FFmpeg`
   - Mac (com Homebrew): `brew install python@3.12 node ffmpeg-full`
2. Feche e abra o terminal, entre nesta pasta e rode: `pip install -U -r requirements.txt` (no Mac, crie antes um ambiente: `python3.12 -m venv venv && source venv/bin/activate`)
3. Teste: `python scripts/baixar.py LINK_DE_UM_VIDEO_SEU videos`
4. Para o Claude usar como skill, copie esta pasta para `.claude/skills/` dentro da sua pasta de usuário.

## Para os vídeos animados

1. Dentro da pasta `animacao`, rode: `npm install playwright` e depois `npx playwright install chromium`
2. Crie uma chave grátis em https://aistudio.google.com/apikey (sem ativar faturamento) e guarde na variável de ambiente `GEMINI_API_KEY`. Nunca escreva a chave dentro destes arquivos.
3. Narrar: `python scripts/narrar.py roteiros/cidades_altas.txt narracao.wav`
4. O passo a passo completo e os comandos do Top 5 estão no `SKILL.md`.

Ainda não testado em Windows nem em Mac: até aqui tudo rodou em Linux.
