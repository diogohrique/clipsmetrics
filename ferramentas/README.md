# Ferramentas da operação dos canais

| Pasta | O que faz |
|---|---|
| `painel/gerar.py` | Gera `relatorios/painel/painel.json` para a "Central dos Canais" (https://claude.ai/artifact/36EyobLyprxqtdHnHa4cew). |
| `instagram/ig.py` | Publica Reels via Meta Graph (`reel(ig_id, video_url, legenda)`). Token injetado pelo proxy. |
| `video/editar.py` | Transcreve, gera título + legenda karaokê no estilo aprovado e renderiza mantendo a qualidade. |

Coleta de números: `relatorios/metricas/coletar.py` e `zerados.py`. Drive: `relatorios/metricas/drive_api.py`.

Credenciais nunca entram no repositório: Meta, YouTube Data API e Cut.Pro são injetadas pelo proxy do ambiente; o login do Drive fica em `/root/.segredos/` (refazer o login se a sessão for recriada).

Decisões e rotina: `notas/decisoes.md`, `notas/analises.md`, `notas/rotina.md`.
