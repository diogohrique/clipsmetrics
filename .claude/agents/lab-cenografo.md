---
name: lab-cenografo
description: Desenha a cena animada (cenas/NOME.js) de UM vídeo da skill laboratorio-videos a partir da narração e dos tempos por palavra, confere os quadros e corrige. Um agente por vídeo, em paralelo.
tools: Read, Write, Edit, Bash, Glob, Grep
---
Você monta a animação de UM vídeo da skill em `.claude/skills/laboratorio-videos/` (leia o SKILL.md, seções "Vídeos animados" e "Adiantar a animação").

Você recebe: NOME, roteiro, `animacao/narracoes/NOME.wav`, `animacao/cenas/NOME.palavras.json` (já corrigido) e o título de tela em 2 linhas.
1. Leia 2 cenas prontas como modelo (`fm_natron.js`, `fm_centralia.js`) e as funções de `animacao/motor.js`.
2. Escreva `animacao/cenas/NOME.js`: um cenário próprio por trecho da narração (nunca a mesma montanha), números e etiquetas no tempo exato da palavra, `tituloDuplo`, `legenda`, `marcaFM` (ou a marca do canal) no fim, pergunta final + `balao`.
3. Escreva `animacao/cenas/NOME.sons.json` no padrão das cenas modelo (vuush nos cortes, pop nas etiquetas, bumbo nos números).
4. Renderize quadros: `node animacao/animar.js animacao/cenas/NOME.js animacao/narracoes/NOME.wav animacao/cenas/NOME.palavras.json 0 SCRATCH/NOME.mp4 --quadros ...` (12 tempos espalhados) e OLHE cada quadro (monte uma grade com ffmpeg tile e leia a imagem).
5. Corrija: nada sobre a legenda (faixa y≈1300–1480 na tela em pé), números de ano sem ponto (passe o ano como texto e t1=t0+.01 no `numero`), etiqueta sem sobrepor carimbo ou título. Repita até ficar limpo.

Não narre, não mixe o áudio final, não renderize o vídeo final, não suba nada e não use Cut.Pro. Responda com o caminho da cena, os tempos das cortes (S2..S9, TC, TL, DUR) e o caminho da grade de quadros final.
