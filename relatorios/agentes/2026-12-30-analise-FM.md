# Análise do canal Fora do Mapa (FM): 30/12/2026

Fontes: `relatorios/metricas/dados/posts-2026-12-08.json` até `posts-2026-12-29.json` juntados (220 posts do FM sem repetição, contando o mesmo post uma vez por rede; vale a leitura mais recente de cada um) e `seguidores-2026-12-08.json` até `seguidores-2026-12-29.json`. Contexto: `notas/rotina.md`, `notas/decisoes.md`, `notas/analises.md`, `relatorios/estoque/cortes.json`.
As semanas contam pela data de publicação: S1 = 01–07/12, S2 = 08–14/12, S3 = 15–21/12, S4 = 22–28/12. Os posts de 29/12 em diante (Tristan etc.) ainda não aparecem nos dados.
Até quando as views crescem (mediana de quanto o post já tinha no dia N, comparado ao valor final): no TikTok, 74% no 1º dia e 99% no 2º; no IG e no YT, cerca de 100% já no 1º dia. Então os números da S4 servem para comparar. Só os posts de 28/12 no TikTok estão uns 25% abaixo do que vão ter.

## 1. Resumo em 5 linhas
1. **TikTok caindo e depois parado**: 10.517 → 9.059 → 7.127 → 7.083 views por semana (mediana 484 → 446 → 315 → 337). Queda de 30% desde o Turcomenistão; com o Congo parou de cair. Seguidores: 9 → 13 (0 / +2 / +2 nas semanas S2–S4).
2. **Instagram subindo em seguidor**: 10.422 → 6.378 → 8.893 → 9.744 views por semana. A mediana fica parada em cerca de 140–180, e quase todo o volume vem de 3 a 5 reels por semana que passam de 900 views. Seguidores: 6 → 22 (+1 / +5 / +10). Por mil views: 0,16 → 0,56 → 1,03. Desde que o Congo entrou, o IG virou a única rede do FM que ganha seguidor.
3. **YouTube: tudo vem de perigo e nada vira inscrito**: 499 → 34 → 1.047 → 3.096 views por semana. Os 4,1 mil das S3–S4 vêm de 4 shorts (Somália ×3 e Coreia do Norte, cerca de 1.000 cada). Os outros 20 shorts avulsos têm de 0 a 24 views. Inscritos: 60 → 61, parado desde 10/12 (0 inscritos com 4.143 views).
4. **Animados**: Top 5 lugares sem ar tem 495 views no TT (+47% sobre a mediana da S4, 337) e 192 no IG (+32%). A Ilha das Cobras tem 421 no IG (2,9× a mediana de 145). No IG, o tempo médio dos dois é de 60 a 68 s, contra cerca de 12 s dos cortes. **No YouTube, os 2 animados têm 0 views.**
5. **Por tipo de conteúdo**: o tema natureza (Congo) traz seguidor no IG (21 curtidas por mil views, 32% dos reels passam de 900). O tema "país estranho e fechado" (Turcomenistão) traz mais view no TikTok (mediana 459, contra 313 do Congo), mas não traz seguidor. O Congo acaba por volta de 03/01.

## 2. O que viraliza
Top 10 pelo **múltiplo da mediana da mesma rede e da mesma semana** (só posts com 500 views ou mais):

| # | Views | Rede | Semana / mediana | ×mediana | Data e hora | Título / série | Duração | Fonte |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.013 | YT | S3 / 2 | 506× | 18/12 16:49 (tarde) | "Na Somália, as explosões são tão frequentes que crianças ficam surdas" | short | posts-2026-12-25 |
| 2 | 1.152 | YT | S4 / 7,5 | 154× | 27/12 18:47 (noite) | "Guarda saca a pistola e atira no meio do caos da Somália" | short | posts-2026-12-29 |
| 3 | 1.002 | YT | S4 / 7,5 | 134× | 25/12 20:59 (noite) | "Na Coreia do Norte, o guia perdeu o sorriso quando o turista pediu uma foto" | short | posts-2026-12-29 |
| 4 | 922 | YT | S4 / 7,5 | 123× | 24/12 17:21 (tarde) | "Na Somália, o guia conta que um comissário foi explodido na noite anterior" | short | posts-2026-12-29 |
| 5 | 1.543 | IG | S3 / 140 | 11,0× | 20/12 16:44 | Congo P3 (rio cruza o Equador 2×) | 44 s, tempo médio 19,5 s | posts-2026-12-27 |
| 6 | 1.509 | IG | S4 / 145 | 10,4× | 22/12 10:09 | Congo P8 (macho prateado) | 67 s, tempo médio 26,8 s | posts-2026-12-29 |
| 7 | 1.456 | IG | S4 / 145 | 10,0× | 26/12 21:28 | Congo P22 (citaunga) | 84 s, tempo médio 35,0 s | posts-2026-12-29 |
| 8 | 1.373 | IG | S3 / 140 | 9,8× | 20/12 10:42 | Congo P2 (peixe que morre) | 48 s, tempo médio 19,8 s | posts-2026-12-27 |
| 9 | 1.353 | IG | S3 / 140 | 9,7× | 21/12 13:20 | Congo P5 (gorila de 200 kg) | 49 s, tempo médio 18,9 s | posts-2026-12-28 |
| 10 | 1.393 | IG | S4 / 145 | 9,6× | 27/12 17:03 | Congo P24 (cocô do hipopótamo) | 70 s, tempo médio 19,0 s | posts-2026-12-29 |

(Duração do IG = a do mesmo corte no TikTok.) Também passaram de 9× a mediana: Turcomenistão P18 no IG (1.697), Congo P17 (1.334) e Turcomenistão P24 (1.318).

Top 5 do TikTok (o TikTok nunca passou de 900; o máximo é 2,2× a mediana):
- Colômbia P15 "a 3 mil metros de altitude, o brasileiro passa mal": 685 (2,2×, 58 s, 16/12 14:45)
- Congo P3 "o rio Congo cruza a linha do Equador duas vezes": 540 (1,7×, 44 s)
- Colômbia P14 "o centro da Ciudad Bolívar surpreende": 519 (1,6×, 58 s)
- Turcomenistão P13 "Ele deixou o carro ligado no meio da avenida": 794 (1,6×, 39 s)
- Turcomenistão P29 "o shopping com estética brega dos anos 80": 723 (1,6×, 30 s)

**O que eles têm em comum:**
- **YouTube**: os 4 hits são **perigo vivido na hora**, com uma pessoa em cena (guia, guarda) e uma ação concreta (explosão, tiro, foto proibida). O título começa por "Na Somália," ou "Na Coreia do Norte,". Os shorts de perigo que contam **história** (Batalha de Mogadíscio: 6; maior ataque, 587 mortos: 9; ex-al-Shabaab: 5; mausoléu: 3) não andaram. Perigo deu 4 hits em 10 shorts; os outros temas (Japão, Suíça, Islândia, Gibraltar, Lapônia, Rússia) deram 0 em 14. Com 4 hits, é um sinal fraco, mas o único que existe.
- **Instagram**: o reel estourado tem o tempo médio 1,6 a 2,8 vezes maior que o resto da mesma série: Congo 19,8 s contra 12,1 s; Turcomenistão 18,0 s contra 10,6 s. A duração do corte é a mesma nos dois grupos (Congo, mediana de 53 s contra 56 s). Quem estoura é o corte que segura a pessoa, não o corte mais curto. Nos dias com post, o IG costuma estourar no máximo 1 reel por dia: 12 dias com 1 hit, 3 dias com 2 e 13 dias com nenhum (28 dias).
- **TikTok**: as views do TikTok e do IG **não andam juntas**. O Congo P2 fez 167 no TT e 1.373 no IG. Os melhores do TT são uma **surpresa concreta vista por um brasileiro ou um turista** num lugar desconhecido (altitude, favela organizada, carro ligado na rua, shopping brega).

## 3. O que dá seguidor
Seguidores ganhos por mil views, por semana (variação no arquivo `seguidores-*.json` dividida pelas views dos posts da semana):

| Rede | S2 (08→15/12) | S3 (15→22/12) | S4 (22→29/12) | Conteúdo da semana |
|---|---|---|---|---|
| IG | +1 / 6.378 = **0,16** | +5 / 8.893 = **0,56** | +10 / 9.744 = **1,03** | Turcomenistão → Colômbia + Congo → Congo |
| TikTok | 0 / 9.059 = **0** | +2 / 7.127 = **0,28** | +2 / 7.083 = **0,28** | idem (no TT, a S2 vai de 09 a 15/12) |
| YouTube | +1 / 34 | 0 / 1.047 = **0** | 0 / 3.096 = **0** | shorts avulsos de perigo + 2 animados |

- **Trazem seguidor**: o **Congo no IG**. Os dias depois de um reel do Congo estourar têm ganho: 20/12 P2 e P3 → +2; 21/12 P5 e P6 → +2; 22/12 P8 → +2; 25/12 P17 → +2; 26/12 P22 → +3. Nas semanas do Turcomenistão, 8 reels estourados (cerca de 1,2 mil cada, de 02 a 13/12) trouxeram só +1 seguidor no IG (6 → 7). O Congo também tem mais curtidas no IG: 21,3 por mil views, contra 9,4 do Turcomenistão e 5,2 da Colômbia.
- **Só trazem view**: o **Turcomenistão** (TT com a maior mediana e 0 seguidores na S2; no IG, 8 hits e +1) e os **shorts de perigo no YouTube** (4,1 mil views e 0 inscritos).
- **Animados**: a amostra é pequena demais para separar seguidores. O +2 no IG em 29/12 coincide com a Ilha das Cobras (421 views, tempo médio de 60 s), mas não há dado por post (sinal fraco).
- `notas/analises.md` (29/12) também traz FM IG 0,63 → 1,03, o que confirma a tendência.

## 4. O que não funciona
- **YouTube com cortes avulsos sem perigo**: 14 posts e 0 hits (de 0 a 24 views). **Animados no YouTube: 0 views nos 2** (o Top 5 já tinha 6 dias quando foi lido, em `posts-2026-12-29`; a Ilha das Cobras, 1 dia). Na S1, os shorts "Turcomenistão Parte N" tiveram mediana de 2 views.
- **Erro de leitura em `notas/analises.md` (29/12)**: lá está escrito "com o animado de 28/12, as views da semana subiram de 1.030 para 3.096". Pelos dados, o animado de 28/12 (Ilha das Cobras) teve **0 views no YouTube**. Os 3.096 vêm de 3 shorts de perigo (922 + 1.002 + 1.152). Vale passar para a auditoria.
- **Zerados**: nenhum no TT nem no IG. YouTube: 6 de 21 (S1), 1 de 5 (S2), 4 de 14 (S3) e 2 de 8 (S4) com 0 views, e quase todo o resto entre 1 e 9.
- **Piores no TikTok** (abaixo de 120 e menos de 0,4× a mediana): Congo P14, a elefanta e a reprodução (26 views, 12:13); P26, o peixe-tigre (84); P25, o peixe-tigre (92); P28, o peixe-elefante (107). Os temas peixe, leopardo e papagaio ficaram todos abaixo da mediana no TT (P18–P21, P25–P28: de 84 a 350, mediana em torno de 165). Okapi, hipopótamo, gorila macho e Equador ficaram acima. Sinal fraco: são 2 cortes por tema.
- **Horário no IG**: a **noite** estoura pouco, com 2 de 28 reels acima de 900 (7%), contra 8 de 28 (29%) de manhã e 8 de 28 (29%) à tarde (todas as séries, sem os animados). A mediana é a mesma nas 3 faixas (138–151); muda só a chance de estourar.
- **Horário no TT**: no geral não há diferença (medianas de 434, 432 e 448 em manhã, tarde e noite). Na S4, a manhã ficou em 202, contra 337 à tarde e 421 à noite (7 posts por faixa, sinal fraco).
- **Colômbia**: a pior série no IG (9% de hits, 5,2 curtidas por mil) e média no TT (mediana 366).

## 5. Temas e formatos para os próximos 7 dias (31/12 a 06/01)
**5 temas/séries de corte (TT + IG)** — o Congo acaba por volta de 03/01. A regra do teste de "Parte 1" já está em `notas/decisoes.md`:
1. **Amazônia (NatureDocs, sub 140088432176791552; 60 cortes com nota ≥5)**: é o mais parecido com o Congo, que é o único tema que trouxe seguidor no IG (1,03 por mil, 32% de hits). Começar pelos bichos grandes (anaconda de 9 m, nota 9,1; onça, 9,0). Peixes e bichos pequenos ficaram fracos no Congo.
2. **Somália (Adilson, sub 127133988334215168; 56 cortes ≥7)**: é o único tema com hit no YouTube (3 de 6 shorts da Somália passaram de 900). Usar os cortes de **cena vivida** (guia, guarda, explosão), não os de história. Pular execuções (regra atual).
3. **Coreia do Norte (Estevam Pelo Mundo, sub 127103491935698944; 38 cortes, 20 com nota ≥7)**: junta "país fechado", o formato que mais deu view no TT (Turcomenistão, mediana 459), com o 3º hit do YouTube (a foto proibida, 1.002). Hoje não está na lista de teste de `rotina.md`; proponho que **substitua a Rússia**.
4. **Islândia (Via Infinda, sub 127330145647861760; 31 cortes ≥7)**: é a curiosidade positiva no estilo "país diferente" (140 presos, sem exército). No YouTube, os 2 shorts da Islândia tiveram 1 e 2 views. Fica como 3ª opção do teste.
5. **Rússia, aldeias (sub 127149102164742144)**: é a mais fraca nos dados (shorts no YT com 3 e 0 views; abandono sem perigo nem curiosidade). Só se uma das outras falhar.

**3 temas de vídeo animado** (Sentinela, Natron, Centralia, Dallol e Bouvet já estão marcados, então ficam de fora):
1. **"O país onde turista não pode tirar foto"** (Coreia do Norte: regras para turistas): repete o hit de 1.002 do YT (foto proibida) e o "país fechado" do TT.
2. **"A cidade onde explosão é rotina"** (Mogadíscio no dia a dia, contado por um guia): 2 dos 4 hits do YT são exatamente isso (explosões, comissário). Mostrar a cena vivida, não a lista de ataques (o "maior ataque" ficou em 9).
3. **"O Portão do Inferno" (cratera de Darvaza, Turcomenistão)**: lugar perigoso dentro da série que mais deu view no TT. A Ilha das Cobras ("lugar proibido") foi o animado mais forte no IG (2,9×).

**Título que mais funciona:**
- YouTube: "Na [país perigoso], [pessoa em cena] + [ação/perigo concreto]". Exemplos:
  - "Na Coreia do Norte, o guia proibiu a foto e apagou o celular do turista 🇰🇵"
  - "Na Somália, o motorista acelera quando vê um carro parado na estrada 🇸🇴"
  - "No Congo, o hipopótamo de 2 toneladas e meia ataca a canoa do guia 🇨🇩"
- TikTok: "[Série] Parte N: [brasileiro/turista] + [surpresa concreta] [emoji] [pergunta]". Exemplos:
  - "Amazônia Parte 1: uma anaconda de 9 metros e 200 kg espera só com os olhos fora d'água 🐍 Você entraria nesse rio?"
  - "Coreia do Norte Parte 1: o brasileiro chega e o guia confisca o passaporte 🇰🇵 Você iria?"
  - "Somália Parte 1: o guia conta que um comissário foi explodido na noite anterior 🇸🇴 Você ficaria?"

(Os exemplos são modelos de formato. O fato de cada um precisa estar no corte real.)

## 6. Testes sugeridos (no máximo 3)
1. **Parte 1 de 4 séries, 2 por dia, de 04 a 06/01**: Amazônia, Somália, Coreia do Norte e Islândia. Medir em 48 h: views no TT contra a mediana da semana (337), se passa de 900 no IG, curtidas por mil no IG (o Congo tem 21) e seguidores do IG por mil views no fim de 4 dias (o Congo tem 1,03). Ficar com a que ganhar em **seguidor no IG**, não em view (a Coreia do Norte entra no lugar da Rússia).
2. **YouTube, de 31/12 a 06/01 (7 dias)**: comparar os animados já marcados com 1 short de perigo vivido (Somália/Coreia, cena com guia), à noite, nos dias sem animado. Medir views em 48 h e inscritos. Base: os animados têm 0 views no YT (n = 2), e o perigo vivido teve 4 hits em 10. **Isso contraria a regra de 28/12 ("YouTube do FM sem cortes"), então precisa do ok do Diogo.**
3. **IG de noite, 7 dias**: no post da noite do IG, usar o corte de maior nota do dia (ou o animado, como a Ilha das Cobras às 21:36, que fez 2,9×). Medir quantos reels da noite passam de 900, contra 7% hoje. Se continuar abaixo de 15%, o problema é a faixa, não o corte.
