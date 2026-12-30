# Análise do canal Corte Seco (CS): 30/12/2026

**Fontes:** `relatorios/metricas/dados/posts-2026-12-08.json` a `posts-2026-12-29.json`, 22 arquivos juntados com Python. Deduplicado por rede + id, valendo a leitura mais recente: 160 posts do CS publicados de 01/12 a 28/12 (83 no TikTok, 70 no Instagram e 7 no YouTube). Os seguidores vêm de `seguidores-2026-12-08.json` a `seguidores-2026-12-29.json`. Contexto tirado de `notas/rotina.md`, `notas/decisoes.md`, `notas/analises.md` e `relatorios/estoque/cortes.json`.
**Semanas usadas (pela data de publicação):** S1 = 01–07/12, S2 = 08–14/12, S3 = 15–21/12, S4 = 22–28/12.
**Fases de conteúdo (pelos títulos e hashtags):**
- 01–12/12: Angela Sirino, psicanálise e fé (Karina Bacchi).
- 13–22/12: Podpah e Rango Brabo (Craque Neto, Samanta Alves, Beca Barreto, Yakuza/Japão e outros).
- 22–23/12: Angela (JesusCopy).
- Desde 24/12: Flow Podcast com Rafael Portugal, Porchat e Afonso Padilha.

**Sobre a idade das leituras:**
- No TikTok do CS, as views quase param depois do 1º dia. A mediana no dia 1 dos posts de 13 a 27/12 é 515, perto da mediana final. Por isso dá para comparar os posts da S4 (lidos com 1 a 7 dias de idade) com as semanas anteriores, que foram lidas com cerca de 7 dias.
- Coluna "d2" = views 2 dias depois de postar, tiradas do arquivo daquela data.

---

## 1. Resumo em 5 linhas
1. **TikTok, views:** a mediana por post subiu de S2 → S3 → S4: 444 → 521 → 574 (+10% na última semana; no d2: 411 → 517 → 603). A soma semanal ficou estável: 8.751 → 11.856 → 11.060 (20 posts na S4 contra 21). Fonte: posts-*.json.
2. **TikTok, seguidores:** praticamente parados. Foram 24 (09/12) → 31 (14/12) → 33 (15/12) → 34 (23/12) → 34 (29/12). Desde 15/12 entrou **só +1 seguidor** em cerca de 21 mil views. Fonte: seguidores-*.json.
3. **Instagram:** deixou de ser zerado quando a fonte mudou para humor (desde 13/12: mediana de cerca de 155 views; antes, com a Angela: 35 de 38 posts com ≤2 views). Seguidores 1 → 3. Desde 24/12 é 1 post por dia (média por post: S3 139, S4 131).
4. **O que dá view:** humor de podcast com famoso + situação concreta e absurda + número. Flow (mediana 606) e Rango Brabo/Beca (621) contra Angela/fé (428; e só 209 em 22–23/12, na mesma semana em que o humor fez 612).
5. **Problema central:** o CS virou um canal "só de view". A taxa de seguidores por 1.000 views no TikTok caiu de 0,80 (S2) para 0,17 (S3) e 0,09 (S4). O aviso "SEGUE PRA RIR TODO DIA 😂" (desde 22–26/12) ainda não mudou isso.

---

## 2. O que viraliza: top 10 no TikTok
"x mediana" = views do post ÷ mediana de views do TikTok do CS na mesma semana (S1 462, S2 444, S3 521, S4 574). Arquivo = leitura mais recente.

| # | Views | x mediana | Data/hora | Faixa | Duração | Fonte/tema | Título (início) | Arquivo |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.292 | 2,25 | 27/12 15:12 | tarde | 50 s | Flow, Rafael Portugal | "Rafael Portugal abriu uma loja de All Star e saiu com dívida de R$ 40…" | posts-2026-12-29 |
| 2 | 1.165 | 2,24 | 20/12 18:48 | noite | 30 s | Rango Brabo | "Rodrigão ouviu "39 anos" e não sabe se foi elogio 😂" | posts-2026-12-27 |
| 3 | 898 | 1,94 | 04/12 19:48 | noite | 44 s | Angela | "Ela critica a mulher bonita… e a inveja aparece 👀" | posts-2026-12-11 |
| 4 | 874 | 1,68 | 19/12 20:43 | noite | 28 s | Rango Brabo (curiosidade) | "As formigas da Terra pesam 1/5 de toda a humanidade 🎙️" | posts-2026-12-26 |
| 5 | 861 | 1,50 | 24/12 18:04 | noite | 55 s | Flow, Rafael Portugal | "Rafael Portugal explica o pobre nível dois e o cachorro-quente dividido" | posts-2026-12-29 |
| 6 | 771 | 1,34 | 24/12 16:31 | tarde | 31 s | Flow, Porchat | "Porchat deu esporro na Tatá e ela ligou das Maldivas agradecendo 😂" | posts-2026-12-29 |
| 7 | 760 | 1,65 | 01/12 20:59 | noite | 63 s | Angela | "As aulas escondidas que os maridos da igreja perceberam 🤫" | posts-2026-12-08 |
| 8 | 697 | 1,21 | 22/12 14:53 | tarde | 37 s | Rango Brabo, Beca Barreto | "O ex chegou verde, de alienígena, falando galatinês 👽😂" | posts-2026-12-29 |
| 9 | 677 | 1,47 | 03/12 15:52 | tarde | 46 s | Angela | "A ferida do abandono do pai vira relacionamento tóxico…" | posts-2026-12-10 |
| 10 | 646 | 1,13 | 25/12 12:21 | manhã | 29 s | Flow, Rafael Portugal | "Rafael Portugal: a loja lota no Natal e no dia 2 de janeiro só volta…" | posts-2026-12-29 |

**Padrão em comum**
- 6 dos 10 são humor de podcast. Dos 4 primeiros, 3 são de humor ou curiosidade.
- Os títulos trazem uma **situação concreta e absurda contada como história**: a loja que faliu, o cachorro-quente dividido, o ex vestido de alienígena.
- Muitos têm **nome do famoso no começo**. Desde 13/12, título com o nome no começo teve mediana de 563 (n=20), contra 492 sem o nome (n=27).
- Muitos têm **número concreto** ("R$ 40 mil", "39 anos", "1/5"). Desde 13/12, título com número teve mediana de 606 (n=13), contra 515 sem número (n=34).
- Os três da Angela no top são todos da S1 (01–04/12) e falam de inveja, igreja e pai: temas de conflito.
- O Instagram não tem viral. Desde 13/12, o melhor post fez 256 views ("Samanta Alves é viciada em Nintendo 64", 16/12, posts-2026-12-23) e todos ficaram entre 120 e 260.

**Por fonte no TikTok** (posts-*.json; mediana das views; likes por 1.000 views)

| Fonte | Posts | Mediana | Mediana d2 | Likes/1k |
|---|---|---|---|---|
| Rango Brabo, Beca Barreto | 4 | 621 | 597 | 47 |
| Flow (Portugal/Porchat/Padilha) | 14 | 606 | 605 | 34 |
| Rango Brabo (outros) | 6 | 552 | 550 | 44 |
| Rango Brabo, Craque Neto | 6 | 488 | 485 | 59 |
| Podpah, Yakuza/Japão | 8 | 486 | 447 | 37 |
| Podpah, Samanta Alves | 5 | 477 | 470 | 71 |
| Angela/psicanálise-fé | 40 | 428 | 358 | 41 |

- Beca, Rango "outros", Samanta e Afonso têm menos de 5 posts cada: sinal fraco.
- O Flow é a fonte com mais view e o menor like por view (34 por 1.000). Samanta e Craque Neto têm menos view, mas o dobro de likes por view.

**Flow por convidado no TikTok:**
- Rafael Portugal: 6 posts, mediana 630. Quatro bons (1.292, 861, 646, 613) e dois fracos em 28/12 (395 e 294).
- Porchat: 5 posts, mediana 605. Todos entre 512 e 771, ou seja, muito constante.
- Afonso Padilha: 2 posts (621 e 543), sinal fraco.

---

## 3. O que dá seguidor
**TikTok: seguidores ganhos por 1.000 views** (seguidores-*.json; views somadas dos posts publicados na semana, posts-*.json)

| Janela | Seguidores | Ganho | Views da semana | Seguidores por 1.000 views | Conteúdo da semana |
|---|---|---|---|---|---|
| 09→14/12 (S2) | 24 → 31 | +7 | 8.751 | **0,80** | Angela (08–12) + Podpah (13–14) |
| 14→21/12 (S3) | 31 → 33 | +2 | 11.856 | **0,17** | Podpah/Rango Brabo |
| 21→28/12 (S4) | 33 → 34 | +1 | 11.060 | **0,09** | Rango/Angela/Flow, já com o aviso de seguir |

- Detalhe diário: os +2 da S3 entraram todos entre 14 e 15/12. De 15/12 até 22/12 o perfil ficou em 33, apesar de cerca de 12 mil views. O único seguidor depois disso entrou em 23/12.
- `notas/analises.md` traz a mesma conclusão com outras janelas: 15→22/12 = 0, e 22→29/12 = 0,09.
- Não dá para separar o efeito da fonte do efeito de a conta ser nova. A S2 tinha só 24 seguidores, e contas novas costumam ganhar mais no começo. Por isso, "a Angela dava mais seguidor" é **sinal fraco**, e não uma conclusão.

**Instagram:** 1 → 2 (19/12) → 3 (22/12).
- S3: +1 em 2.925 views, cerca de 0,3 por 1.000.
- S4: +1 em 919 views, cerca de 1,1 por 1.000.
- São só 2 seguidores: sinal fraco.

**Quais séries ou temas trazem seguidor e quais só trazem view**
- **Só view:** Flow, Rango Brabo e Podpah. São quase todas as views desde 15/12 e quase 0 seguidor. São cortes soltos de famosos, sem motivo para seguir o Corte Seco, porque quem assiste segue o famoso ou o podcast.
- **Seguidor:** não há nenhuma série ou tema do CS com ganho claro de seguidores nos dados. O CS nunca teve série numerada ("Parte N"), o formato que traz seguidor no CC e no FM (ver `notas/decisoes.md`, item "Parte 1 de cada série fixada").
- **Comentários:** quase zero no canal todo. Foram 7 comentários somados em 83 posts do TikTok. O "Comenta 1 pra sim, 2 pra não" da fase Angela não gerou comentário.

---

## 4. O que não funciona
- **Angela/fé no CS:**
  - Em 22–23/12, os 4 posts do TikTok fizeram 381, 217, 201 e 165 views (mediana 209). Na mesma semana, o humor fez mediana de 610 (n=16). Fonte: posts-2026-12-29.json.
  - Os 10 piores posts do TikTok no período são todos da Angela, entre 120 e 217 views (de 0,26x a 0,43x a mediana da semana).
  - Temas que mais afundaram: "Subiu na caixinha de gilete" (120), "Foi atrás do governador" (128), "Casamento não é guerra" (154), "Independente… missão família" (155).
  - Dentro da Angela de 01 a 12/12: fé/igreja teve mediana de 491 (n=11), relacionamento 470 (n=11) e famosos/carreira 398 (n=10).
- **Instagram com conteúdo da Angela:** 35 de 38 posts com ≤2 views, total de 179 views em 38 posts.
  - O mesmo perfil passou para cerca de 155 por post com humor.
  - Isso é correlação: o volume também mudou (3/dia e depois 1/dia).
- **Zerados no Instagram desde 13/12:**
  - Craque Neto em 13/12 (0 views), Yakuza em 14/12 (18).
  - Dois posts em 17/12 com 2 views cada (Craque Neto e Yakuza).
  - Rodrigão em 20/12 (0): o mesmo corte fez 1.165 no TikTok.
  - Angela em 22/12 (0).
  - No total, 6 de 34 posts. A mesma fonte foi bem no TikTok, então a falha parece ser do Instagram ou da entrega, não do corte. Fonte: posts-2026-12-20 a 12-29.
- **Flow abaixo da mediana:**
  - "Rafael Portugal pega o violão e canta o sertanejo…" (294 views, 54 s, 28/12).
  - "…reconheceu o enfermeiro da colonoscopia…" (395 views, 44 s, 28/12).
  - Os dois ficaram bem abaixo da mediana do dia 1 (515). Música e piada de constrangimento físico foram mal. Sinal fraco (n=2).
- **YouTube do CS:** 7 posts em 01–07/12 com 4 views no total (posts-2026-12-08 a 12-14). Está parado desde 08/12, e os dados confirmam a decisão.
- **Horários:** não há faixa claramente fraca.
  - TikTok, mediana no d2 de todo o período: manhã 485, tarde 477, noite 445.
  - S4: tarde 684 (n=5, sinal fraco), manhã 569, noite 573.
  - Instagram desde 13/12, sem Angela: manhã 151, tarde 162, noite 154.
- **Duração no TikTok** (d2):
  - <30 s: 558 (n=12)
  - 30–35 s: 447 (n=24)
  - 35–45 s: 499 (n=18)
  - 45–60 s: 494 (n=8)
  - >60 s: 424 (n=3)
  - Não há padrão claro. O top 1 tem 50 s e o top 2 tem 30 s.

---

## 5. Temas e formatos para os próximos 7 dias

### 5 temas/séries de corte
1. **Rafael Portugal: histórias de dinheiro e pobreza.** Dado: All Star 1.292, pobre nível dois 861, loja no Natal 646, pizza do valentão 613. É a melhor fonte do Flow. Ainda no cache (sub 127118728940363776, `cortes.json`), se não foram usados: "Padre italiano reconhece Rafael Portugal na igreja de São Pedro" (nota 9,6), "Professor salvou a vida dele com bolsa de teatro" (9,3), "Confunde leito de rio com leito de hospital" (9,1). Evitar cortes de música ou violão (294 views).
2. **Porchat: fãs e bastidores de famosos, sem política.** Dado: 5 posts entre 512 e 771, a fonte mais constante. Na sub 127164149226151936, os cortes de nota mais alta são políticos ("500 corruptos", "elite ri"). Seguir a regra de `rotina.md` e pular esses.
3. **Rango Brabo: momentos absurdos ao vivo (Beca Barreto e Rodrigão).** Dado: Beca teve mediana de 621 (n=4) e Rodrigão fez 1.165 (o 2º maior do canal). O cache tem várias subs de Rango Brabo ainda não vistas nos posts do CS: Whindersson (127118779347501056), Defante/Cabelinho (127133982239891456), Valen Bandeira (127149082879328256), Mizael (127239605585584128) e Fadinha (127239599537393664). Alternar com o Flow. Sinal fraco por fonte, mas o Rango Brabo como um todo teve mediana de 552 a 621 com 16 posts.
4. **Curiosidade com número dentro do podcast** (do tipo "formigas pesam 1/5 da humanidade" ou "Yakuza caiu de 180 mil para 20 mil"). Dado: 874 e 637 views, acima da mediana da semana. Sinal fraco (n=2), mas casa com o padrão de títulos com número (606 contra 515).
5. **Afonso Padilha: perrengues leves** (patinete e McLaren, frango de Caxias na marmita). Dado: 621 e 543 views, sinal fraco (n=2). Atenção: os cortes de nota mais alta dessa sub (127224555923701760) falam de morte da mãe, velório e UTI. São pesados e fogem do "rir todo dia", então é melhor pular.

### 3 temas de vídeo animado
O CS nunca postou vídeo animado, e todos esses temas são **hipótese baseada no que viralizou em corte**. O YouTube do CS está parado, então isso seria para TikTok e Instagram, se o Diogo aprovar.
1. **"Top 5 famosos que faliram antes da fama"**: parte do top 1 do canal (loja de All Star, R$ 40 mil de dívida, 1.292 views) e do padrão "dinheiro e pobreza" do Rafael Portugal.
2. **"Como a Yakuza encolheu 90%"** (de 180 mil para menos de 20 mil membros): o tema Yakuza/Japão teve 8 posts com mediana de 486 e o corte da "lei" fez 637. É curiosidade com número.
3. **"Top 5 fatos absurdos que parecem mentira"** (no estilo "as formigas pesam 1/5 da humanidade", 874 views): curiosidade numérica foi o formato que mais passou da mediana fora do humor puro.

### Formato de título que mais funciona
**[Nome do famoso] + [ação concreta e absurda] + [número/detalhe específico] + 😂** (desde 13/12: título com nome teve mediana de 563 contra 492; título com número, 606 contra 515).
Exemplos:
- "Rafael Portugal foi reconhecido por um padre italiano dentro da Basílica de São Pedro 😂"
- "Porchat recebeu 200 xingamentos num dia e respondeu um por um 😂"
- "Beca Barreto subiu no palco com 3 corotes na cabeça 😂"

O conteúdo de cada exemplo precisa bater com o que acontece no corte.

---

## 6. Testes sugeridos (máx. 3)
1. **Série numerada no CS para gerar seguidor.**
   - O teste: 1 dos 3 posts do dia vira "Histórias do Rafael Portugal | Parte N" (ou Rango Brabo | Parte N), com a Parte 1 fixada e o aviso "SEGUE PRA VER A PARTE N+1 👉".
   - Medir: seguidores do TikTok por 1.000 views, contra a base de 0,09 (S4).
   - Duração: 7 dias.
2. **Título com nome e número contra título sem os dois.**
   - O teste: alternar os títulos por dia ou por faixa.
   - Medir: views no dia 1 (que no CS é quase o final).
   - Duração: 7 dias, ou seja, 21 posts.
   - Base atual: 606 contra 515.
3. **Rango Brabo contra Flow no mesmo dia.**
   - O teste: em vez de 3 do Flow, 2 do Flow e 1 do Rango Brabo, sempre na mesma faixa, girando a faixa.
   - Medir: mediana no d1, likes por 1.000 views (Rango 44–59 contra Flow 34) e seguidores.
   - Duração: 7 dias.
