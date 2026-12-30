# Análise do canal Casos de Crime (CC), 30/12/2026

Agente: analista-canal. Dados até a coleta de 29/12.

**Fontes**
- **[P]** `relatorios/metricas/dados/posts-2026-12-08.json` … `posts-2026-12-29.json`: juntei os 22 arquivos e dedupliquei por rede + id, ficando com a leitura mais recente. São 261 posts do CC: TikTok 83, YouTube 84, Instagram 94.
- **[S]** `relatorios/metricas/dados/seguidores-2026-12-08.json` … `seguidores-2026-12-29.json`.
- **[R07] [R14] [R21] [R28]**: `relatorios/semanal/2026-12-07…28-casos-de-crime.md`.
- **[N]**: `notas/analises.md`, `notas/decisoes.md` e `notas/rotina.md`.
- **[E]**: `relatorios/estoque/cortes.json`.

**Como ler os números**
- As semanas vão de segunda a domingo. "Views" são as views de cada post na última leitura.
- Cada arquivo de posts só cobre 7 dias. Por isso, os posts até 21/12 foram lidos com cerca de 7 dias no ar. Os de 22 a 27/12 têm de 1 a 6 dias (mediana de 5), e os de 28/12 só 1 dia, então a última semana está subcontada.
- Os números podem diferir um pouco dos relatórios semanais, que recontam as semanas.
- A semana de 30/11 está parcial em [P]: o TikTok só aparece a partir de 01/12.
- Não há duração no YouTube nem no Instagram em [P]. Não há "% assistido" no YouTube [R28].

---

## 1. Resumo em 5 linhas
1. **TikTok:** as views acompanham a série, não a semana.
   - Mediana por semana: 858 → 921 → 324 → 316 [P].
   - Views da semana: 16,4 mil → **80,7 mil** (Esposa Perversa) → 16,6 mil → 10,3 mil [P].
   - Seguidores por semana: +903 → +587 → +774 → +508 [R07, R14, S].
2. **YouTube:** volta–queda–volta.
   - Mediana: 1.110 → 400 → **8** → 630 [P].
   - Os Shorts não foram distribuídos entre 10 e 14/12 [R14]. Na semana de 21/12, o Maníaco do DF voltou a ter cerca de 900 de mediana [P].
   - Inscritos: +29 → +10 → +7 → +11 [R07, R14, S].
3. **Instagram:** pequeno e caindo.
   - Mediana: 135 → 101 → 130 → **23** [P].
   - Posts com menos de 10 views na semana: 3 → 8 → 3 → 7.
   - Seguidores: +6 → −1 → +2 → +2. Com números tão pequenos, é sinal fraco.
4. **O que manda é o gancho do caso.** A Esposa Perversa teve mediana de 1.821 no TikTok [P]. A Suzane teve 848, o Maníaco 372 e o Filho Herói 260.
   - Os 2 posts que viralizaram (33,8 mil e 21,8 mil) mostram **a suspeita fazendo algo estranho em cena**.
5. **Seguidor vem de viral, não de volume.** O TikTok ganha uma base de cerca de 55 a 95 por dia sem viral [S].
   - Com a Esposa Perversa, foram 137 a 188 por dia (12 a 16/12).
   - No YouTube, o Maníaco trouxe 2,5 inscritos por dia (24 a 28/12). O Filho Herói trouxe 0,4 por dia (17 a 24/12) [S].

---

## 2. O que viraliza

### Top 10 do canal [P]
"Mediana" é a mediana da mesma rede na mesma semana. "x" é quantas vezes o post fez a mediana.

| # | Views | Rede | Data/hora | Duração | Série | Título (início) | Mediana | x |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.800 | TikTok | 13/12 21:11 (noite) | 69 s | Esposa Perversa P6 | "logo depois do crime, a esposa aparece [arrumada]" | 921 | **36,7** |
| 2 | 21.800 | TikTok | 13/12 11:57 (manhã) | 36 s | Esposa Perversa P4 | "a irmã joga água na cara da esposa que [ria no velório]" | 921 | **23,7** |
| 3 | 6.829 | TikTok | 11/12 13:21 (manhã) | 34 s | Suzane P31 | "os vizinhos contam que a casa [não tinha festas]" | 921 | 7,4 |
| 4 | 5.315 | TikTok | 14/12 12:26 (manhã) | 70 s | Esposa Perversa P7 | "a filha conta que o pai sempre dizia…" | 324 | **16,4** |
| 5 | 4.090 | TikTok | 26/12 12:47 (manhã) | 47 s | Maníaco do DF P4 | "outra mulher, Genir, sai do condomínio…" | 316 | **12,9** |
| 6 | 3.000 | YouTube | 05/12 15:29 (tarde) | — | Suzane P14 | "O namoro proibido" | 1.110 | 2,7 |
| 7 | 2.429 | TikTok | 13/12 14:07 (tarde) | 42 s | Esposa Perversa P5 | "a esposa tentou tirar selfie com o marido [no caixão]" | 921 | 2,6 |
| 8 | 2.142 | TikTok | 14/12 14:28 (tarde) | 38 s | Esposa Perversa P8 | "a vizinha ouve a esposa gritando ao telefone…" | 324 | 6,6 |
| 9 | 2.059 | TikTok | 01/12 17:59 (tarde) | 56 s | Suzane P3 | "Os detalhes que só alguém de dentro…" | 858 | 2,4 |
| 10 | 1.899 | YouTube | 08/12 19:35 (noite) | — | Suzane P24 | "Ela dizia amar os pais" | 400 | 4,7 |

**Melhores no YouTube na semana de 21/12** [P]: Maníaco P1 "A advogada que sumiu" 1.324 (2,1x a mediana de 630), Maníaco P4 "O carro branco" 1.143 e Filho Herói "A pescaria" 1.115.

**Melhores no Instagram** [P]:
- Suzane P14: 311 (2,3x).
- Esposa Perversa P4: 185.
- Filho Herói P19: 177. É 7,7x a mediana daquela semana, mas a mediana estava em 23.

### O que eles têm em comum
1. **Uma cena concreta de comportamento estranho de alguém próximo à vítima.** A esposa ri no velório, aparece arrumada, tenta uma selfie no caixão. Outra mulher sai do condomínio. A casa não tinha festas.
   - 8 dos 10 primeiros têm esse formato.
   - Nenhum deles fala de procedimento (processo, cartório, perícia).
2. **Personagem feminina no centro**, como suspeita ou vítima: 9 dos 10.
   - O Filho Herói, com protagonista homem e uma busca de 10 anos, não tem nenhum post no top 20 do TikTok.
3. **O pico vem nas partes 4 a 8, não na P1.**
   - Esposa P4, P6 e P7; Maníaco P4.
   - Na Esposa, a P1 fez 1.899 e a P4 fez 21.800 [P]. Na prática, o gancho mais forte do caso estava no meio.
4. **Horário:** 6 dos 8 posts de TikTok do top 10 saíram entre 11:57 e 14:28.
   - O nº 1 saiu às 21:11. A manhã ajuda, mas não explica o viral.
5. **Duração:** não define.
   - Os virais têm de 34 a 70 s.
   - Nas semanas de 07, 14 e 21/12, os posts de 60–89 s ficaram em 1,46x a mediana (9 posts) e os de menos de 40 s em 0,86x (36 posts) [P].
   - Só que os longos fortes são da Esposa, e os longos do Filho Herói (66–74 s) estão entre os piores. A série pesa mais que a duração: **não conclusivo**.

---

## 3. O que dá seguidor

### Seguidores por 1.000 views, por semana
Seguidores de segunda a segunda, divididos pelas views dos posts publicados na semana.

| Semana | TikTok | YouTube | Instagram |
|---|---|---|---|
| 30/11–06/12 | +903 / 16,4 mil* = 55 | +29 / 20,6 mil = **1,41** | +6 / 2,8 mil = 2,1 |
| 07–13/12 | +587 / 80,7 mil = **7,3** | +10 / 11,0 mil = 0,91 | −1 / 1,6 mil = −0,6 |
| 14–20/12 | +774 / 16,6 mil = 47 | +7 / 5,9 mil = 1,19 | +2 / 1,9 mil = 1,05 |
| 21–27/12 | +508 / 10,3 mil = 49 | +11 / 12,3 mil = 0,89 | +2 / 1,3 mil = 1,6 |

\*Semana parcial. Seguidores: [R07] e [R14] para as 2 primeiras semanas, [S] para as outras. Views: [P].

**TikTok: a taxa por mil views engana.** A conta tem 86 mil seguidores e ganha um piso diário que não depende dos posts novos. Por isso a semana viral parece ter a pior taxa (7,3). O ganho dela apareceu nos dias seguintes. Diferenças diárias [S]:

| Período | Série no ar | Seguidores/dia |
|---|---|---|
| 09–12/12 | fim da Suzane | 43 a 76 |
| 12–16/12 | **Esposa Perversa viral** (P4/P6 em 13/12) | **137 / 137 / 188 / 138** |
| 16–21/12 | Filho Herói (+ restos da Esposa) | 97 → 73 |
| 21–25/12 | Filho Herói | 84 → 55 |
| 25–28/12 | Maníaco (P4 com 4 mil em 26/12) | 60 / **89 / 88** |
| 28–29/12 | Maníaco P10–12 | 50 |

- Um viral de 20 a 30 mil views quase dobra o ganho diário por cerca de 4 dias.
- Um post de 4 mil sobe o ganho em cerca de 30 por dia, por 2 dias.
- Sem viral, a base cai devagar: de 97 para cerca de 55 por dia.

**YouTube** [S]:
- Maníaco do DF: 586 → 596 de 24 a 28/12, ou **2,5 inscritos por dia**.
- Filho Herói: 583 → 586 de 17 a 24/12, ou 0,4 por dia.
- Suzane: +29 na semana de 30/11, com a melhor taxa por mil views (1,41).
- Esposa Perversa: não dá para medir, porque saiu no período sem distribuição.

**Instagram:** +1 a +6 por semana. É sinal fraco em qualquer recorte.

### Quais séries trazem seguidor e quais só trazem view
| Série | Traz seguidor? | Dado |
|---|---|---|
| Esposa Perversa | **Sim, a que mais trouxe** (TikTok) | 137–188 por dia em 12–16/12 [S]. Mediana de 1.821 no TikTok [P]. |
| Maníaco do DF | **Sim no YouTube**, moderado no TikTok | 2,5 inscritos/dia no YouTube. TikTok de 60 para 89/dia depois da P4 [S]. |
| Suzane | Views constantes no YouTube, seguidor médio | Mediana de 1.019 no YouTube [P]. 1,41 inscrito por mil views na semana de 30/11. |
| Suzane P31 (6,8 mil views) | **Só view** (sinal fraco, 1 post) | Saiu em 11/12. Ganho de 11 para 12/12: +64, dentro da base [S]. Era curiosidade ("a casa sem festas") sem arco que puxe para seguir. |
| Filho Herói | **Nem view nem seguidor** | Mediana de 260 no TikTok. Base caindo de 97 para 55 por dia. 0,4 inscrito/dia no YouTube. |

---

## 4. O que não funciona

1. **Casos com arco longo de investigação ou procedimento.**
   - Filho Herói: 27 posts, mediana de 260 no TikTok, contra 848 a 1.821 das séries com suspeita em cena [P].
   - Piores do TikTok nas 3 últimas semanas [P]:
     - Filho Herói P25 "ao abrir o processo…": 79.
     - P22 "meia hora de atraso…": 174.
     - Maníaco P8 "as imagens do condomínio mostram o carro…": 187.
     - Filho Herói P6: 202.
     - Filho Herói P24 "a servidora do cartório…": 221.
   - Processo, cartório, câmera e carro sem pessoa fazendo algo não prendem.
2. **TikTok à tarde (14h–18h) é a faixa mais fraca em todas as semanas** [P]:

   | Semana | Manhã | Tarde | Noite |
   |---|---|---|---|
   | 07/12 | 1.080 | 696 | 885 |
   | 14/12 | 377 | 288 | 474 |
   | 21/12 | 366 | 257 | 331 |

   - Somando 07 a 27/12 (21 posts por faixa): manhã 617, noite 424, tarde 325.
3. **Partes finais de série no Instagram.** Com a regra de "3 partes atrás", o Instagram fica postando o fim de um caso que já acabou no TikTok [P]:
   - Filho Herói P20, P22, P24, P25, P26 e P27: 1 a 4 views.
   - Suzane P27–33: 3 a 7 views.
   - Esposa P7, P9 e P11: 4 a 9 views.
   - Dos 19 posts de Instagram com menos de 10 views entre 07 e 28/12, 6 saíram de manhã, 5 à tarde e 8 à noite.
   - **Não é o horário.** Os relatórios semanais apontavam faixas fracas diferentes a cada semana: a manhã em 07/12, a tarde em 14/12, a tarde e a noite em 21/12 [P].
4. **YouTube "liga/desliga".**
   - Abaixo de 10 views: 4 posts na semana de 07/12, 11 na de 14/12 e 4 na de 21/12 [P].
   - Os Maníaco P9–12 (27 e 28/12) estão com 0 a 5 views, mas com 1 a 2 dias no ar. Conferir na próxima coleta antes de concluir.
5. **Engajamento:** só 21 comentários em 83 posts do TikTok (0 no Filho Herói) [P].
   - A pergunta de comentário não está gerando conversa. A regra nova de 22/12, com pergunta aberta [N], ainda não mostra efeito: o Maníaco tem 2 comentários.

---

## 5. Temas e formatos para os próximos 7 dias (31/12 a 06/01)

Já está agendado até 02/01 [N, rotina.md]:
- Maníaco P19–22.
- Shannon P1–2 e Clodimar P1–2.
- Idaho P1 em 02/01.
- Comparar as P1 em 03/01.
- Longo deitado da Mona Lisa em 04/01.

### 5 temas ou séries de corte
1. **Continuar a vencedora do teste das P1 (decidir em 03/01).** Mas não julgar só pela P1.
   - Por quê: na Esposa e no Maníaco, o pico veio na P4 (21,8 mil e 4,1 mil), com a P1 em 1.899 e 598 [P].
   - Sugestão: em cada caso, colocar logo na P1 ou P2 o corte de comportamento estranho mais forte. Foi o que a rotina fez com a Esposa P4–6 e deu certo [N, rotina.md item C].
2. **Clodimar Pedrosa Lô** (Marcos Campos, 49 cortes, 31 com nota ≥8) [E].
   - Por quê: é caso brasileiro com suspeitos próximos e muito estoque.
   - O formato que mais rendeu foi caso BR com pessoa próxima suspeita: Esposa Perversa, Márcia e Mônica fizeram 20 a 30 mil views [P, N].
   - Ressalva: a Suzane também é caso BR e rendeu menos (mediana de 848). O vídeo-fonte dela era entrevista com o delegado [R07].
3. **Idaho** (Jaqueline Guerreiro, 76 cortes, 51 com nota ≥8; a P1 é "a foto antes do crime") [E, N].
   - Por quê: é o maior estoque bom, com 4 vítimas jovens e um mistério sobre o suspeito.
   - Atenção: o crime é a facadas. Pular qualquer detalhe gráfico, como foi feito na Esposa.
   - Sinal fraco: ainda não há nenhum post desse canal-fonte.
4. **Shannon Melendi** (31 cortes, 14 com nota ≥8) [E].
   - Por quê: o tema "colega obcecado" e "mulher que some" é o mesmo gancho da P1 do Maníaco ("A advogada que sumiu", a melhor do YouTube na semana de 21/12, com 1.324) [P].
   - Estoque curto: serve como série de cerca de 10 partes.
5. **Novo episódio do Investigação Criminal no formato "Esposa Perversa"** (suspeita mulher, comportamento estranho filmado, depoimentos da família).
   - Por quê: é o formato com maior mediana (1.821 no TikTok) e com o maior ganho de seguidores do mês [P, S].
   - As fontes do Investigação Criminal no estoque já foram usadas: Suzane, Esposa, Filho Herói, Mônica e Maníaco [E].
   - **Precisa do ok do Diogo**: vídeo novo pode custar crédito [N, rotina.md].

### 3 temas de vídeo animado
Não há métrica de nenhum animado do CC nos dados: nenhum título de animado aparece em [P]. Os temas abaixo seguem a linha do canal, sem violência gráfica [N, roteiros 23/12], e o gancho que funciona nos cortes: mistério, "sumiu" e reviravolta. Já feitos: BC, Taça, Alcatraz, Cooper, Antuérpia, Trem e Mona Lisa.
1. **O roubo do Museu Isabella Stewart Gardner (1990).** Dois falsos policiais levam 13 obras, que nunca foram achadas. Tem "sumiu" e mistério sem solução, como a Mona Lisa e a Taça.
2. **Frank Abagnale, o golpista que talvez tenha mentido até sobre os golpes.** Já foi proposto como alternativa em `notas/roteiros/2026-12-24-longos-deitados-temas.md`. Tem reviravolta e não tem violência.
3. **O roubo das joias do Green Vault, em Dresden (2019).** Um clã familiar leva joias de 300 anos em minutos, e parte delas foi recuperada anos depois. É assalto sem vítima, com final de reviravolta.

### Formato de título que mais funciona
**TikTok:** `Caso <nome> Parte N: <quem> + <ação estranha concreta em cena>`.
- É o formato dos 5 maiores do canal, contra os títulos de procedimento entre os piores.
- 3 exemplos no formato (adaptar ao corte real):
  - "Caso Clodimar Parte 2: o suspeito volta ao hotel no dia seguinte como se nada tivesse acontecido"
  - "Caso Shannon Parte 3: o colega aparece no grupo de buscas e pergunta mais que todo mundo"
  - "Caso Idaho Parte 2: a colega de quarto vê um homem mascarado e volta a dormir"
  - Conferir cada detalhe no corte antes de usar. São modelos, não fatos verificados.

**YouTube:** um mistério curto, de 2 a 4 palavras, + `| Caso <nome> Parte N #shorts`.
- "O namoro proibido" fez 3.000, "A advogada que sumiu" 1.324 e "O carro branco" 1.143 [P].
- Na semana de 30/11, títulos de 9 a 11 palavras foram de 437 a 1.703. Não há diferença clara por tamanho, então mantenha o curto (sinal fraco).

---

## 6. Testes sugeridos (no máximo 3)

1. **Teste das P1 (já combinado) com regra de decisão.**
   - Medir: views no TikTok em 48 h, views no YouTube em 48 h e seguidores por dia no TikTok, comparados com a base de cerca de 55/dia [S].
   - Duração: 3 dias (01 a 03/01; o Idaho até 04/01).
   - Vencedora: a de mais views em 48 h. Se nenhuma passar de 600 no TikTok (a P1 do Maníaco fez 598), puxar o corte de comportamento estranho mais forte do caso vencedor para a P2 ou P3.
2. **Instagram no mesmo dia do TikTok quando o caso novo começar** (acabar com os "3 atrás").
   - Medir: a mediana do Instagram e o nº de posts com menos de 10 views, contra a semana de 21/12 (mediana de 23 e 7 posts abaixo de 10) [P].
   - Duração: 7 dias.
3. **Esposa Perversa P4, P5 e P6 de volta no YouTube.** No YouTube elas saíram com 7 a 14 views durante o período sem distribuição (10–14/12), então o público de lá nunca viu os ganchos que fizeram 21,8 mil e 33,8 mil no TikTok [P, R14].
   - Como: 1 por noite, em 3 dias, com título curto de mistério.
   - Medir: views em 48 h contra a mediana do YouTube da semana (630 na de 21/12) e inscritos por dia contra os 2,5/dia do Maníaco [S].
   - **Precisa do ok do Diogo**, porque repete conteúdo no mesmo canal.

---

O analista não editou nenhum outro arquivo, não postou, não agendou e não usou o Cut.Pro.
