# Auditoria da operação — 30/12/2026

Feita às ~23h de 29/12 (BRT), antes da rotina de 30/12. Fontes: repositório (`notas/`, `ferramentas/`, `relatorios/`, `.claude/skills/laboratorio-videos/`) e os registros do agendador no scratchpad (`rot/posts*.json`, `criados*.json`, `horarios*.json`, `usados.json`, `fila17.json` = fila do Cut.Pro em 29/12 12:20 UTC, `animados_agendados.json`, `longos_agendados.json`, `deitados_agendados.json`). Só li os arquivos. Não mudei nada, não postei e não agendei.

O que foi conferido por script: 2.559 itens da fila (1.110 posts), 584 itens dos planos locais, 74 fontes do cache de cortes, 22 dias de métricas, todo o histórico do git atrás de chaves.

**O que está em ordem:** nenhum corte repetido na mesma rede, nenhum corte usado em dois canais, nenhum minuto :00/:15/:30/:45, nenhum caso abaixo dos 20 min do dia anterior nem abaixo dos 6 min entre canais (de 20/12 a 12/01), nenhum "Comenta 1/2" na fila futura, nenhum item de TikTok do MH nem de YouTube do CS, IG do MP e do CS só à noite, FM YouTube sem cortes desde 28/12, IG do CC 3 partes atrás, nenhuma falha de postagem desde 20/12, TikTok dos animados marcado como IA (`isAigc`), nenhuma chave no repositório nem no histórico do git.

---

## Os 5 itens mais urgentes

1. **Buraco a partir de 03/01 e 3 decisões vencendo no mesmo dia** (alta). Os cortes estão agendados até 02/01. Em 03/01 só há o longo do FM e o animado Natron. A rotina de 30/12 precisa preencher 03 e 04/01, e no dia 03/01 vencem três coisas ao mesmo tempo: o Congo acaba (sobram 4 cortes: P44–46 em 03/01 e P47 sozinho), o teste de Parte 1 do FM começa (Somália, Islândia, Rússia e Amazônia, 2 por dia em 04–05/01) e o CC escolhe entre Shannon e Clodimar. Deixar essas escolhas prontas antes da rotina de 31/12.
2. **Ferramentas e histórico que evitam corte repetido existem só no scratchpad (/tmp)** (alta). `usados.json`, `posts*.json`, `mp_trocar.json`, `fim_feitos.json`, `horarios*.json`, `gerar_h.py`, `plano*.py`, `estoque.py`, `longos_agenda.py`, `deitados_agenda.py` e `animados_agendados.json` não estão no repositório. `ferramentas/cutpro/usados_rebuild.py` (linhas 16–20) depende de `posts*.json` e `mp_trocar.json` porque "a API às vezes deixa de listar posts antigos" (erro real em 27/12, `notas/analises.md:27`). Se o scratchpad for limpo ou a sessão recriada, a proteção contra repetição perde o histórico e o gerador de horários some.
3. **`notas/rotina.md` tem regras velhas que contradizem as decisões** (alta/média). Como ele é a cópia do prompt da tarefa agendada, a rotina pode voltar a usar essas regras: "Comenta 1 pra sim, 2 pra não" nos modelos de legenda, "Nunca narração de IA" e "2 posts de YouTube do FM" (detalhes no setor 1).
4. **03/01: FM YouTube com 2 posts** (média). O Natron sai às 17:37 (post 140472959202099200) e o longo Sentinela às 19:59 (post 138708512909430784). A própria rotina diz, na linha 71, que o longo "ocupa o FM YT do dia, então não pôr outro FM YT nesse dia". Mover o Natron para 02/01 ou 04/01 (nenhum dos dois tem FM YT), ou registrar que o Diogo aceita os dois.
5. **Modo Hype sem próxima saga** (média). The Last of Us termina com P27 em 02/01. Sobram 22 cortes, todos com nota ≥7, o que dá até ~09/01. Pela regra do teste de série (Partes 1 em 2–3 dias seguidos e decisão em 48 h), as candidatas precisam estar escolhidas até ~05/01. Não há nenhuma nas notas.

---

## 1. Rotina diária (`notas/rotina.md`, `ferramentas/`)

**Erros**
- **Média.** `notas/rotina.md:21`, `:22`, `:24` e `:28`: os modelos de legenda (Angela, Congo, CC, MP) ainda trazem "Comenta 1 pra sim, 2 pra não". A regra de 22/12 (`:62`) aboliu isso. A fila futura está limpa, mas quem copiar o modelo reintroduz.
- **Média.** `notas/rotina.md:35`: "Nunca narração de IA." Isso contradiz os animados narrados (voz Puck), hoje a estratégia do FM YouTube (2 por semana, `notas/decisoes.md` 29/12) e os longos de MP/CC/MH. `decisoes.md` (23/12) só liberou "para esse teste".
- **Média.** `notas/rotina.md:10`: "Os 2 posts de YouTube do FM: um na faixa da tarde e um na da noite". Isso contradiz o item B (`:7`, só animados e longos) e a regra de 22/12 (`:56`, 1 por dia à noite). A linha `:56` também ficou velha: FM YouTube = "1/dia, só temas de perigo" já não vale desde 28/12.
- **Baixa.** `notas/rotina.md:25–32`: o bloco "SÉRIES (situação em 13/12, agendado até 17/12)" fala de Angela, Esposa Perversa, Filho Herói e Resident Evil, tudo encerrado. Ele mistura com o que vale e deixa o prompt mais longo.
- **Baixa.** `notas/rotina.md:9` pede o 4º Short do MP "numa faixa sem outro post do MP". Com 3 posts em 3 faixas isso é impossível. Na fila, o 4º cai sempre numa faixa ocupada (ex.: 31/12 15:37 e 17:37, ambos à tarde). Além disso, 31/12 17:37 (MP YT, `rot/posts_mp4.json` item 2) fica fora das faixas (tarde até 17:30, noite a partir de 18:00).
- **Baixa.** Os animados do FM YT (Natron 17:37 em 03/01, Dallol 17:41 em 09/01) também ficam no vão entre tarde e noite.
- **Baixa.** `notas/decisoes.md:47–54`: o bloco "## 15/12" do Congo aparece duas vezes, com horários diferentes para a Parte 1 (21:31 e 21:17).

**Riscos**
- A rotina lê `rotina.md` + `decisoes.md` + `analises.md` (~400 linhas com instruções que se sobrepõem). Quanto mais regra velha, maior a chance de a tarefa agendada seguir a errada.
- A frase "Se mudar o prompt, atualizar este arquivo também" depende de disciplina manual. Não dá para conferir daqui se o prompt da tarefa agendada está igual ao arquivo.

**Melhorias**
- Reescrever `rotina.md` só com o que vale hoje (volume, horários, legendas atuais, séries em curso) e mover o histórico para `decisoes.md`. Esforço: 1 h.
- Criar um script de checagem (`ferramentas/cutpro/checar_fila.py`) que rode depois de agendar e acuse: minuto proibido, <20 min do dia anterior, <6 min entre canais, faixa errada, "Comenta 1", edit_id repetido, FM YT com mais de 1 post, MH TikTok, CS YouTube. Os scripts desta auditoria já fazem quase tudo isso. Esforço: 1–2 h.

## 2. Agendamentos (fila do Cut.Pro + planos locais)

**Erros**
- **Média.** 03/01 tem 2 posts no FM YT (Natron 17:37 e longo 19:59), ver item 4 do topo.
- **Baixa.** Os planos locais `rot/posts22.json`–`posts26.json` ainda têm "Comenta 1/2" e o IG do MP/CS de manhã e de tarde. As correções foram feitas direto na API em 22/12 e os arquivos não foram atualizados. Hoje não afeta nada (os posts já saíram), mas o histórico local não bate com o que foi publicado.
- **Baixa.** `rot/posts31.json` não traz as 2 trocas do MP de 27/12 ("criança que não é ouvida", edit 127153070701936640, e "quem fica do seu lado", edit 127134303120924672). Elas só existem em `fila17.json`. `criados31.json` tem 20 linhas e `posts31.json` tem 18. Os dois edit_id estão em `usados.json`, então hoje não há risco. Mas se a API deixar de listar esses posts e o scratchpad for refeito, `usados_rebuild.py` não os encontra.

**Contagem por dia** (fila + animados, longos e deitados; MP YT = 4 com o teste)
- 29/12 a 01/01: completos (MP 3 TT / 4 YT / 1 IG, FM 3+1 animado, CS 3 TT / 1 IG, MH 3, CC 3 + IG 3).
- 02/01: completo. FM sem YT (permitido: dia sem animado = sem post).
- **03/01 em diante: só especiais** (longos, deitados e animados). Precisa da rotina.

**Riscos**
- `horarios03.json` foi gerado em 24/12, antes de o Natron existir. Conferi: o Natron (17:37) fica a 13 min do CC IG das 17:24 e não viola nada. Já a partir de 04/01, os horários novos precisam respeitar o Natron, o Centralia (06/01 17:23), o Dallol (09/01 17:41), o Bouvet (12/01 17:27) e os deitados (04–07/01, 19:11–19:47) na regra dos 20 min e dos 6 min. `gerar_h.py` só existe no scratchpad, e não dá para ver se ele lê `animados_agendados.json` e `deitados_agendados.json`.
- `usados.json` também inclui os edit_id de posts com falha. Nada grave, mas cortes que falharam nunca voltam ao estoque.
- `fim_segue.py` tenta todo dia pôr o aviso de seguir nos animados, longos e deitados e registra "sem titulo" (`rot/fim29.log`). Não quebra nada, mas é ruído no log.

**Melhorias**
- Passar `gerar_h.py` para `ferramentas/cutpro/` e fazê-lo ler sempre os 3 arquivos de especiais. Esforço: 30 min.
- Pôr os animados do FM também no TikTok e no IG. Hoje Natron, Centralia, Dallol e Bouvet saem só no YouTube (`ferramentas/cutpro/fm_anim_agenda*.py`, uma conexão só), mas o Top 5 animado rendeu +62% no TikTok e +34% no IG sobre a mediana do FM (`analises.md` 25/12). Precisa do ok do Diogo. Esforço: 15 min por vídeo.

## 3. Cortes e estoque (`relatorios/estoque/cortes.json`)

Cortes livres = não usados, conferidos contra `usados.json`:

| Canal | Série em curso | Livres (nota ≥7) | Dura até |
|---|---|---|---|
| FM TT/IG | Congo | 4 depois de P43 | **03/01** (P47 sobra sozinho) |
| FM (próximas) | Somália 49, Islândia 29, Rússia 21, Amazônia 31 | — | teste em 04–05/01 |
| MH | The Last of Us | 22 | **~09/01**, sem próxima saga |
| CC | Shannon 17, Clodimar 29, Idaho 60 | — | OK |
| MP | Joel Jota 89, Divã 89, Paulo Vieira 38, PodPeople 26, Lutz 45, Angela/Karina 54 | — | OK (meses) |
| CS | Porchat 88, Padilha 86, Rafael Portugal 63 | — | OK (meses) |

**Erros**
- **Média.** Não há próxima saga do MH (item 5 do topo).
- **Baixa.** `relatorios/painel/manual.json:235–264`: o estoque do painel está irreal. O "cortes_prontos" diz CS 1000, FM 520, MH 530 e MP 600, mas o real é CS ~240, MH 22 na série, FM 4 no Congo. O "dura_ate" diz "fim de dezembro" para CC e MH.

**Riscos**
- Temas proibidos: na fila futura não achei nada grave. Os únicos termos sensíveis são "morta"/"matou"/"sangue" em contexto aceitável: MP 31/12 15:37 "a mãe preferia ela morta" (história de fé, dentro do estilo de superação), TLOU P19 "sangue" (ficção) e TLOU P16 "Quase matou o aliado". Atenção quando o FM entrar na Somália: a regra manda pular execuções e o cache tem esses cortes.
- O CC volta a apostar em casos novos justo quando o programa de recompensas do TikTok pode ser reaberto (janeiro, `rotina.md:33`).

**Melhorias**
- Fazer o `gerar.py` do painel calcular o estoque sozinho a partir de `cortes.json` + `usados.json`, em vez de número escrito à mão. Esforço: 1 h.
- Deixar 2–3 candidatas de saga do MH já no cache (o cacador-cortes pode propor). Processar custa crédito e precisa do ok.

## 4. Skill de vídeos (`.claude/skills/laboratorio-videos/`)

**Erros**
- **Média.** Os roteiros animados do FM não têm fonte registrada em lugar nenhum do repositório: `roteiros/fm_natron.txt`, `fm_centralia.txt`, `fm_dallol.txt`, `fm_bouvet.txt`, `fm_darvaza.txt` e `fm_hashima.txt`. Os 20 roteiros de 23/12 têm fontes em `notas/roteiros/2026-12-23-skill-20-roteiros.md`, mas o trabalho do lab-pesquisador e do lab-checador de 29/12 não foi salvo. Mesmo assim, a descrição dos vídeos no YouTube diz "fatos conferidos em fontes públicas" (`ferramentas/cutpro/fm_anim_agenda2.py:4`). Conferi os números principais e eles batem com o que é conhecido: pH do Natron ~10,5; Centralia 1962, 5 moradores no censo de 2020; Dallol ~34–35 °C de média nos anos 60; Bouvet e o bote de 1964; Darvaza com ~70 m e Kourounis em 2013; Hashima com mais de 5 mil moradores e fechamento em 1974. Falta só deixar isso documentado.
- **Baixa.** Narrações que não estão no repositório: as dos 4 longos (`longo_*`) e dos 4 deitados (`deitado_*`). As cenas, palavras e sons existem, mas sem o `.wav` não dá para renderizar de novo se precisar corrigir algo depois de publicado.
- **Baixa.** Arquivos soltos fora do git (`git status`): `animacao/narracoes/fm_darvaza.wav`, `fm_hashima.wav` e `animacao/cenas/fm_darvaza.palavras.json`. Provavelmente é trabalho em andamento de outro agente. Commitar quando fechar.
- **Baixa.** Cenas sem sons/palavras/narração: `mh_bigode`, `mh_top5`, `mp_cafu`, `mp_casa`, `mp_dificil`, `mp_procura`, `mp_rowling`. São rascunhos adiantados de 23/12 (sem áudio real), ok se forem tratados como fila.

**Conferido e OK**
- Voz Puck como padrão (`scripts/narrar.py:6`). Nenhum `atempo` em narração. Título em CAPS no motor (`animacao/motor.js:30`). Chave do Gemini só pelo ambiente, num arquivo temporário com permissão 600 que é apagado no `finally`.
- Os roteiros do FM fecham com "Comenta aqui e segue o Fora do Mapa". Não é "Comenta 1/2", está ok.

**Melhorias**
- Salvar a pesquisa e o parecer do checador de cada roteiro em `notas/roteiros/AAAA-MM-DD-<tema>-fontes.md` (o modo equipe já gera isso; é só gravar). Esforço: 5 min por vídeo.
- Guardar o `.wav` e o `MIX.wav` final de todo vídeo publicado (ou subir no Drive). Esforço: 10 min.

## 5. Dados e painel (`relatorios/metricas/dados/`, `relatorios/painel/`)

**Erros**
- **Baixa.** Tarefas vencidas e testes sem resultado em `relatorios/painel/manual.json`: "comparar-horarios-variados" (prazo 16/12, linha ~200), "comparar-fm-yt" (20/12, linha ~207), os testes "Horários diferentes" (fim 16/12), "FM YouTube curiosidades avulsas" (fim 20/12) e "YouTube do CS parado" (fim 22/12), todos "em andamento" e sem resultado.
- **Baixa.** Há um alerta velho em `manual.json` (linha 7): "Os 4 longos 16:9 … estão prontos, esperando aprovação". Eles foram aprovados em 28/12 e estão agendados de 04 a 07/01.

**Dados**
- Não falta nenhum dia de 08/12 a 29/12. O de 30/12 sai na rotina de hoje.
- Nenhum valor nulo nos posts. A queda do IG do MP/CS de 21 para 7 posts por semana é a mudança para 1 por dia, não coleta quebrada.
- Saltos de seguidores conferidos: @diogohrique IG 231→542 em 12/12 (viral da Casas Bahia, explicado), MP YT 41→77 em 19/12 e 100→135 em 27/12 (virais, explicados).
- Números estranhos para conferir no app: o **IG do MP tem 1 seguidor** em todas as coletas desde 08/12. O FM YouTube está parado em 60–61 inscritos há 3 semanas. O MH IG tem 2. Pode ser verdade (conta "não recomendada"), mas vale confirmar uma vez se o `followers_count` da Meta não está lendo outra conta.

**Riscos**
- O teste de 4 Shorts/dia do MP será avaliado em ~05/01. A coleta pega só 7 dias corridos (`coletar.py`, `desde = hoje − 7`) e roda às ~09:20 BRT, então o dia da coleta entra pela metade. Comparar por dia completo.
- Retenção do YouTube continua indisponível (sem OAuth), e é a métrica que mais ajudaria a julgar os animados.

**Melhorias**
- `gerar.py` marcar sozinho tarefa vencida e teste com fim passado sem resultado. Esforço: 30 min.

## 6. Segurança

**Erros:** nenhum. Nenhuma chave, token ou senha nos arquivos versionados nem em todo o histórico do git (procurei padrões `AIza…`, `EAA…`, `ya29.`, `GOCSPX-`, `Bearer …`, `key=`, `token`, chaves privadas). As ocorrências de `refresh_token`/`access_token` são nomes de campo no código (`ferramentas/youtube/yt.py:51,60–61`, `relatorios/metricas/drive_api.py:17–20`, `src/sources/googleAuth.ts`, `worker/src/index.ts:67–72`), sem valor. `.gitignore` cobre `.env`, `client_secret*.json` e `token*.json`. `/root/.segredos/` fica fora do repositório, com permissão 600 nos arquivos de token.

**Riscos**
- Está pendente desde dezembro, em `relatorios/painel/manual.json` (tarefa "apagar-client-secret-drive", linha ~186): "Apagar do Drive o JSON do cliente Google (client_secret)". O segredo do OAuth continua guardado no Drive.
- `/tmp/.../scratchpad/authurl.txt` tem uma URL de login OAuth com o `client_id` (não é segredo) e um `state` velho. Baixo, mas pode ser apagado.
- `/root/.segredos/state` tem permissão 644 (os outros arquivos têm 600). Baixo.

**Melhorias**
- O Diogo apagar o client_secret do Drive. Esforço: 2 min.
- Um hook de pre-commit com a mesma busca de padrões desta auditoria. Esforço: 20 min.
