---
name: laboratorio-videos
description: Duas coisas. (1) Cortes: transforma um vídeo longo em cortes verticais para TikTok, Reels e Shorts; transcreve, escolhe e pontua os momentos, mostra uma tabela para aprovação e só então edita com câmera seguindo o rosto, gancho e legenda. (2) Vídeos animados narrados feitos do zero (desenhados por código, narração Gemini TTS voz Puck, trilha e efeitos), como o "Top 5 lugares onde falta ar" do Fora do Mapa. Use quando pedirem cortes, clips, shorts, melhores momentos, pontuar trechos, ou um vídeo animado/narrado/história/top 5 para algum canal.
---

# Laboratório de cortes

`$D` é a pasta deste arquivo; `$PY`, um Python com faster-whisper, opencv-python-headless e numpy e pillow.

## 0. Baixar (se vier um link)
```bash
$PY $D/scripts/baixar.py LINK videos            # ou só um trecho: LINK videos 10:00-40:00
```
O YouTube recusa a maioria dos vídeos em servidor na nuvem: rode no computador da pessoa. Se aparecer BLOQUEADO, não insista nem peça cookies ou senha; peça o arquivo.
Só vídeo da própria pessoa ou que ela tenha direito de usar.

## 1. Transcrever e preparar
```bash
$PY $D/scripts/transcrever.py VIDEO.mp4 T.json small 4
$PY $D/scripts/preparar.py ANALISE VIDEO.mp4=T.json
```
Vídeo longo: transcreva em blocos paralelos e **junte antes de ler** com `juntar.py`. História que cai na emenda se perde se os blocos forem lidos separados.
A transcrição `small` serve só para achar o momento; ela erra nomes e termos. O texto da legenda vem da segunda transcrição (passo 4).

## 2. Escolher (leitura do Claude)
Leia **todo** o `ANALISE/leitura.txt`. O som é só apoio: histórias fortes costumam ser contadas em voz baixa.
Procure histórias, não assuntos: algo acontece, muda ou é revelado. Escreva todos os candidatos razoáveis em
`ANALISE/candidatos.json` (formato no topo de `pontuar.py`), inclusive os que você reprovaria, para a nota ter comparação.

Notas de 0 a 10. Use a régua, não a impressão geral:

| Critério | 9-10 | 6-7 | 3-4 |
|---|---|---|---|
| **gancho** (30) primeiros 3 s, só com o que é DITO | fato chocante, conflito ou pergunta imediata | situação concreta que promete algo | apresentação, data, currículo |
| **contexto** (25) um estranho entende | completo sozinho | falta um nome ou detalhe | depende do que veio antes |
| **desfecho** (25) | revelação ou virada na última frase | conclui a ideia | só para |
| **emoção** (10) | medo, choque, riso, injustiça, luto | curiosidade | informação neutra |

Ritmo (10) é medido pelo script. Contexto ou desfecho abaixo de 5 reprova, seja qual for a soma.
- Comece na frase que prende, não na que apresenta. Use `comeca_em` e `termina_em` para cortar dentro de uma frase.
- Termine logo após o desfecho.
- Mire 30 a 90 s. Se a história é forte e curta, mantenha: o desconto é pequeno.
- Série em partes: cada parte precisa passar sozinha no critério de contexto.
- Se nada passar de 60, diga isso. Não complete a lista com cortes fracos.
- `gancho` (texto na tela) tem de ser verdadeiro. Nunca invente fato, nome ou número.
- `risco`: vítima real identificada, menor de idade, acusação sem condenação, imagem forte, direitos do vídeo.

### Título: obrigatório em todo corte
O script recusa corte sem título de tela, 2 alternativas e título do post. Escreva 5, descarte os mornos, fique com 3.
- Abra uma pergunta que só o vídeo responde: conflito, condição, virada ou detalhe estranho. Não entregue o final.
- Use um fato concreto do trecho. "Ele abriu a ficha no IML e conhecia a vítima" prende; "História chocante de um legista" não diz nada.
- Um estranho entende sem conhecer o caso. Até 2 linhas de 26 letras, parte forte em *destaque*.
- Na tela sai sempre em CAIXA ALTA (o script converte). O título do post fica em escrita normal.
- A 2ª linha entra meio segundo depois da 1ª. Escreva a 1ª para criar expectativa e a 2ª para dar a virada.
- O título completa a primeira fala, não a repete.
- Chamativo, mas verdadeiro: o vídeo precisa cumprir o que o título promete. Em crime, nada de culpar quem não foi condenado.
- O título do post acrescenta algo ao da tela e leva o nome do caso, quando houver.

## 3. Pontuar e pedir aprovação
```bash
$PY $D/scripts/pontuar.py ANALISE
```
Confira na saída se as primeiras palavras prendem e as últimas fecham. Mostre a tabela e **espere a resposta** antes de renderizar.

## 4. Editar os aprovados
```bash
$PY $D/scripts/pontuar.py ANALISE --aprovar 1,3
$PY $D/scripts/transcrever.py VIDEO.mp4 TRECHO.json large-v3-turbo 4 INICIO DURACAO   # transcrição precisa, com folga de 3 s
$PY $D/scripts/cortar2.py ANALISE/clipes/1-....json SAIDA.mp4
```
Aponte `transcricao` do clipe para o TRECHO, confira início e fim pelos novos tempos, corrija nomes e termos em `corrige`
e marque 1 ou 2 pontos de `enfase`. Depois rode `$PY $D/scripts/conferir.py CLIPE.json SAIDA.mp4` (acusa fala vazando no fim: o Whisper pula o "né" e estica a palavra anterior) e olhe quadros do resultado (`scripts/folha.sh`) antes de entregar.

## 5. Aprender
Ao publicar, registre uma linha em `dados/previsoes.csv`, com a animação usada. Após 7 dias, preencha views e retenção.
Compare com posts da mesma época e do mesmo caso, nunca com a média geral. Só mude os pesos com 30 ou mais cortes medidos.

### Teste das 5 animações do título
`batida`, `digitando`, `palavras`, `deslize`, `tarja` (parte 2 coberta até 1,1 s). O `--aprovar` já distribui em rodízio e com sorteio: **não troque a animação pelo gosto**, senão o teste perde o valor.
- Um corte leva uma animação só. Não poste o mesmo vídeo 5 vezes na mesma conta.
- Durante o teste, mude só a animação: mesmo estilo de título, legenda e faixa de horário.
- Retenção: usar os números do próprio Instagram, TikTok Studio e YouTube Studio, digitados na planilha. O CutPro não faz parte desta skill.
- `$PY $D/scripts/comparar_animacoes.py $D/dados/previsoes.csv` diz se já há vencedora. Mínimo de 8 posts por animação (40 no total).

## O que os dados do Casos de Crime mostraram (TikTok, 288 posts, set-dez/2026)
- O **caso** pesa muito: mediana de 23,5 mil views em Márcia Lanzane e 242 em Filho Herói.
- Dos 22 vídeos com menos de 30 s, nenhum passou de 3x o normal da época; nas outras faixas, 6% a 22%. É a origem do desconto.
- Palavras do título (morte, família, pergunta, número) **não** separaram bem os bons dos ruins. Não dê nota por palavra-chave.
- As views só trazem título e duração, não o conteúdo falado. Os pesos acima são julgamento editorial, ainda não validados.

## Narração por IA (vídeos feitos do zero)

- Voz oficial: **Puck, estilo narrador** (Gemini 3.1 Flash TTS, plano grátis). Escolhida pelo dono do canal de ouvido.
- `python scripts/narrar.py roteiros/NOME.txt SAIDA.wav`. Nunca acelerar o áudio depois de pronto: soa artificial. O ritmo vem do estilo pedido.
- Mandar o roteiro inteiro em um pedido só; o plano grátis tem limite por minuto e pode mudar.
- Antes de narrar: conferir os fatos em fonte, mostrar o texto e esperar o ok.
- Se a cota diária do modelo 3.1 acabar (10 pedidos/dia), usar a MESMA voz Puck no modelo de reserva, que tem cota grátis separada: `TTS_MODELO=gemini-2.5-flash-preview-tts python scripts/narrar.py ...`. O 2.5-pro não tem cota grátis.

## Vídeos animados (desenhados por código, sem CutPro e sem créditos)

1. Roteiro com fatos conferidos em `roteiros/`, aprovado pelo dono do canal.
2. `scripts/narrar.py` (voz Puck B) e `scripts/transcrever.py` (tempo por palavra).
3. Uma cena por arquivo em `animacao/cenas/NOME.js`: `DUR`, `quadro(t,n)`, cenário próprio para cada lugar; nunca repetir a mesma montanha.
4. Conferir antes: `node animacao/animar.js CENA NARRACAO PALAVRAS INICIO SAIDA --quadros 1,3,5` e olhar os quadros.
5. Sons em `cenas/NOME.sons.json`; `animacao/mixar.py` junta voz, trilha gerada e efeitos (earshot). Escutar o nome que a earshot devolve: ela pode trocar o som pedido.
### Formato: em pé (Shorts/Reels/TikTok) ou deitado (vídeo longo do YouTube)
- Padrão: em pé, 1080x1920. Para vídeo longo do YouTube, pôr `//@formato 16x9` na primeira linha da cena: o `animar.js` passa a desenhar em 1920x1080.
- No motor, use `W`, `H`, `CX` (centro x), `CY` (centro y) e `DEITADO` em vez de números fixos. Legenda (`LEG_Y`), título, `numero`, `placa`, `pilula`, `fita`, `neon`, `treme` e as marcas finais já se ajustam sozinhos; as marcas finais (`marcaFM`, `marcaCanal`) são desenhadas em pé e encaixadas no centro por `emPe()`.
- Na tela deitada: título no topo (até y≈190), número grande em y≈300–420, conteúdo entre y≈220 e 880, legenda em y≈950. Usar a largura: cenário espalhado nos lados, não tudo no meio.
- Cena de exemplo: `animacao/cenas/teste_16x9.js`. Thumbnail: `node animacao/thumb.js cenas/thumbs_X.js PASTA` (desenho em coordenadas 1280x720, salvo em 1920x1080).
- Ao subir no agendador, informar `width:1920,height:1080` para vídeo deitado.

6. Render final com `--audio MIX.wav`. Correções de palavra na legenda (nome errado pelo Whisper) vão em `cenas/NOME.corrige.json` ({"palavra como saiu": "como deve ficar"}), uma por vídeo; nunca no `animar.js`. Título em CAPS, legenda com a palavra falada em amarelo, nada cobrindo rosto.

### Aprendizados do primeiro vídeo (Top 5 lugares onde falta ar)

- Abrir falando e mostrando "TOP 5" no primeiro segundo; fechar com a logo e "segue o Fora do Mapa".
- Marca: `animacao/marcas/foradomapa.jpg` (a versão `_tela` tem o preto puro, para não aparecer retângulo).
- Uma cena pode juntar outras: `//@inclui ARQUIVO.js como NOME` e `//@imagem NOME caminho`.
- Voz sempre bem acima da trilha: `mixar.py` já deixa a fala uns 2,5 dB mais alta que no piloto.
- Refazer o vídeo: `python animacao/mixar.py animacao/narracoes/top5_ar.flac 0 61.77 animacao/cenas/top5_ar.sons.json MIX.wav 8.9,37.3,44.8` e depois `node animacao/animar.js animacao/cenas/top5_ar.js animacao/narracoes/top5_ar.flac animacao/cenas/top5_ar.palavras.json 0 SAIDA.mp4 --audio MIX.wav`.
- Instalar: ver `LEIA-ME.md` (Python + `requirements.txt`, Node 18+ com `playwright` e Chromium dentro de `animacao/`, ffmpeg e curl no PATH). Efeitos novos: earshot, `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`.
- A chave do Gemini nunca entra no repositório: segredo de rede no ambiente ou variável `GEMINI_API_KEY`.


## Adiantar a animação antes do áudio (23/12)
- `python scripts/falsa.py ROTEIRO.txt PALAVRAS.json SILENCIO.wav` gera tempos estimados e um áudio mudo para montar e conferir os quadros sem gastar narração.
- Nas cenas novas, os tempos vêm de `ancoras([...])` (em motor.js), que acha as palavras-âncora na narração. `'>palavra'` = início da palavra seguinte, `'<palavra'` = fim da palavra. `NAR` é a duração da narração. Use `DUR=Math.max(NAR+.6,TL+4.1)`.
- Quando o áudio real chegar: narrar, transcrever e renderizar. A cena se ajusta sozinha. Evite âncoras em números ("sessenta" pode virar "60" na transcrição).
- Peças prontas no motor: marOnda, arvoreB, pinheiro, pilula, carimbo, barco, navio, balao, contorno, tituloDuplo, marcaFM.

## Modo equipe (vários agentes) — 29/12
Para os animados (2 ou mais vídeos de uma vez), dividir o trabalho entre agentes em `.claude/agents/`:
1. **lab-pesquisador**, um por tema, em paralelo: fatos com fonte, divergências, mitos, ganchos.
2. O Claude principal escreve os roteiros com a pesquisa.
3. **lab-checador**, um por roteiro, sem ver a pesquisa: confere frase por frase. Corrigir o que vier AJUSTAR antes de mostrar.
4. Mostrar ao Diogo e esperar o ok.
5. Narrar e transcrever no principal, um de cada vez (cota de 10 pedidos/dia). Corrigir as palavras da legenda.
6. **lab-cenografo**, um por vídeo, em paralelo: cena, sons e quadros conferidos.
7. Principal: mixar e renderizar o final.
8. **lab-revisor**, um por vídeo: lista de problemas; corrigir e renderizar de novo.
9. Mostrar ao Diogo e só agendar com o ok dele.
Nenhum agente narra, agenda, usa Cut.Pro, gasta crédito ou recebe a chave do Gemini. Para um corte só ou tarefa pequena, fazer sem agentes.
### Equipe de análise e gestão (30/12)
- **analista-canal** (um por canal, em paralelo): relatório em `relatorios/agentes/` com o que viraliza, o que dá seguidor, temas e formatos para a semana. O **lab-pesquisador** e o **cacador-cortes** leem esse relatório antes de propor temas.
- **cacador-cortes** (um por canal): vídeos-fonte e séries novas para cortes; só propõe, processar custa crédito e precisa do ok do Diogo.
- **auditor**: erros, riscos e melhorias de cada setor (rotina, agendamentos, estoque, skill, dados, segurança).
- **ceo**: junta analistas + auditoria + decisões e escreve o plano de ação da semana com as decisões que precisam do Diogo.
- Ordem semanal (segunda): analistas e auditor em paralelo → CEO → plano mostrado ao Diogo → o que ele aprovar vira tarefa da rotina.
