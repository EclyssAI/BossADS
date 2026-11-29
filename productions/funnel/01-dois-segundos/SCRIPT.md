# Funil 01 — "Seu corte morre nos primeiros 2 segundos" · roteiro

Rascunho para aprovação. Brief: `BRIEF.md` · Post: `copy.json` (mesma pasta).

| Campo | Valor |
|---|---|
| Pilar | **P2: ofício de corte para streamer** (`docs/marketing/FUNIL_DE_VENDAS.md` §3.1) |
| Ângulo (rotação `/viralizei`) | **Número específico** ("2 segundos") no gancho; título no molde gringo "Bro Had ONE Job…" → "Seu corte só tinha UMA missão…" + pergunta que divide opinião. Por ser a 1ª peça, não há repetição. A próxima P2 deve girar para **Identidade** ou **Curiosity Gap** |
| Etapa do funil | **Topo: Atenção**, com saída para **Lead** (Kit do Corte, link na bio → captura de e-mail com consentimento). Sem checkout, por causa dos portões G1–G4 |
| Métrica principal | **Retenção de 3 s** por plataforma: TikTok (retenção no segundo 3 da curva), Shorts ("continuaram assistindo" × "deslizaram"), Reels (taxa de pulos). Secundárias: salvamentos + compartilhamentos por 1.000 views (utilidade do P2), comentários na pergunta, cliques no link da bio por UTM; depois de B2/B3, `lead_signup` por visita |
| Critério de corte (kill) | Leitura em **72 h** com **≥ 300 views por plataforma**. A peça é **reprovada** (o gancho e a abertura não são reaproveitados; o próximo P2 troca de ângulo) se, em pelo menos 2 das 3 redes: TikTok retenção 3 s < 50 %, Shorts "continuaram assistindo" < 60 % ou Reels taxa de pulos > 50 %. Os limites são iniciais e não há linha de base; recalibrar depois de 10 peças. Um vídeo sobre os 2 primeiros segundos que perde gente nos 3 primeiros desmente o próprio pilar |
| Duração | **26,0 s** (voz ~23,5 s + cauda de 2,4 s). Faixa aceitável: 22–28 s depois do alinhamento |
| Formato | 9:16 · 1080×1920 · 30 fps · −14 LUFS |

## 1. Narração (texto exato enviado ao ElevenLabs)
Voz "Marcio — Viral Hook Narrator" · `eleven_v4` · PT-BR · 1 geração. **343 caracteres** com a tag (331 sem ela) · 61 palavras.

```
[energetic] Seu corte morre nos primeiros dois segundos. Abre no pico: o grito, o susto, a jogada. Nada de "e aí, galera"; o contexto vem depois. Gancho na tela, até sete palavras. E legenda palavra por palavra: tem gente vendo sem som. O Clipei Aqui já legenda seus cortes assim. Trinta ganchos no Kit do Corte, link na bio. Senão... já sabe.
```

- "Clipei Aqui" é a grafia fonética. Na tela sempre aparece **ClipeiAKI**.
- "dois", "sete" e "trinta" vão por extenso na fala e como algarismo na legenda (2, 7, 30) quando melhora a leitura.
- Aceite da take: a transcrição do Whisper bate com o texto e a marca sai "Clipei Aqui", não "Clipei a Kai". Se falhar, faz-se **uma** 2ª geração e escolhe-se a melhor (teto de 700 caracteres).
- **Costura verbal do loop**: "Senão… já sabe:" emenda com "Seu corte morre nos primeiros dois segundos" quando o vídeo recomeça.

## 2. Legenda karaokê (só a fala; 2–3 palavras por bloco; palavra falada em #FFD400 a ~1,12×; sem rosa)
Gancho (modo manchete, terço superior, as linhas se acumulam e as 7 palavras ficam visíveis juntas de ~2,6 s a 3,0 s):
`SEU CORTE MORRE` · `NOS PRIMEIROS` · `2 SEGUNDOS`

Corpo (terço inferior, um bloco por vez):
`ABRE NO PICO` · `O GRITO,` · `O SUSTO,` · `A JOGADA` · `NADA DE` · `"E AÍ, GALERA"` · `O CONTEXTO` · `VEM DEPOIS` · `GANCHO NA TELA` · `ATÉ 7 PALAVRAS` · `E LEGENDA` · `PALAVRA POR PALAVRA` · `TEM GENTE` · `VENDO SEM SOM` · *(sem bloco em "O Clipei Aqui": quem "diz" a marca é o wordmark real na barra do cartão. Lição 12 da rodada 2: a marca nunca é legenda)* · `JÁ LEGENDA` · `SEUS CORTES ASSIM` · `30 GANCHOS` · `NO KIT` · `DO CORTE` · `LINK NA BIO` · `SENÃO… JÁ SABE`

Os blocos trocam só nos tempos das palavras (`vo_align.py`), quantizados por quadro, e nunca ficam por cima de texto da própria imagem (peças, capa do Kit).

## 3. Tabela de beats (tempos previstos; o Motion Director re-cronometra pelo Whisper)
Protagonista único: **o corte**, um cartão vertical de papel no feed de papel. Uma câmera contínua, sem corte seco.

| Tempo | Voz | Texto na tela | O que a imagem faz | Câmera |
|---|---|---|---|---|
| 0,00–2,60 | "Seu corte morre nos primeiros dois segundos." | gancho em manchete: SEU CORTE MORRE / NOS PRIMEIROS / 2 SEGUNDOS (cada palavra bate quando é falada, ~90 % da largura) | **Quadro 0 já tem ação.** Na borda de cima do cartão, a barra de progresso é um **pavio aceso**, com faíscas (crepitar a partir do quadro 0) que correm da esquerda para a direita em 2,0 s. Dentro do cartão está o "começo morto": céu escuro com luzes no horizonte (recorte de `fw_burst.jpg` sem a explosão). Um **dedo de papel recortado** sobe da borda inferior. Em 2,0 s o pavio apaga num sopro de fumaça. Em ~2,25 s o dedo dá um peteleco e o cartão é **passado para cima** (whoosh, hit 1) | começa justo no pavio e recua devagar em 0–2,0 s, revelando o cartão inteiro; em 2,25 s faz um **chicote para cima** junto com o cartão (≤ 0,22 s, motion blur), com o feed riscando |
| 2,60–2,85 | (respiro) | o gancho continua legível | **Rebobina**: o chicote freia com mola e volta (scrub de fita para trás, whoosh reverso curto) ao mesmo cartão. O dedo recua meio caminho e fica pairando | a mola devolve a câmera ao cartão, com overshoot leve |
| **2,85–3,30** **O MOMENTO** | "Abre…" | as letras do gancho são **espalhadas pela onda do estouro** | Sem pavio e sem espera: o cartão já abre no **pico**. `fw_burst_v.jpg` explode e **atravessa a moldura até cobrir 100 % do quadro**. Hit principal (impacto + cama sobe +4–6 dB). O dedo que ia passar **para e recua** para fora do quadro | **push-through**: a câmera atravessa a moldura do cartão para dentro da foto |
| 3,30–6,00 | "…no pico: o grito, o susto, a jogada." | karaokê: ABRE NO PICO · O GRITO, · O SUSTO, · A JOGADA | três **punch-ins**, um em cada palavra, sempre no fogo e nunca nas silhuetas de público, todos da mesma noite: `fw_burst_v` (zoom 1,00) → `fw_flash_v` (1,12) → `fw_clip3_v_raw` (1,18). As faíscas seguem por cima, em paralaxe | zoom alternado, trocas no começo de cada palavra (0–110 ms antes), deriva lenta dentro de cada plano |
| 6,00–9,20 | "Nada de 'e aí, galera'; o contexto vem depois." | karaokê: NADA DE · "E AÍ, GALERA" · O CONTEXTO · VEM DEPOIS | a foto volta a ser o cartão. Embaixo dele, uma **fita de tempo de papel** com dois trechos: um longo e **chapado** (miniaturas do céu escuro, onda quase reta) seguido de um curto e **cheio de picos** (miniaturas do fogo). Em "Nada de", uma linha de tesoura em tinta **corta** o trecho chapado (snip leve). Em "vem depois", o trecho chapado **desliza com mola para trás** do trecho de pico: a ordem vira pico → contexto | **recua** para fora da foto e **inclina para baixo** até a fita; dolly lateral acompanhando o trecho que muda de lugar |
| 9,20–11,60 | "Gancho na tela, até sete palavras." | 7 peças de papel com o próprio gancho (SEU / CORTE / MORRE / NOS / PRIMEIROS / 2 / SEGUNDOS) + contador 1→7 · karaokê: GANCHO NA TELA · ATÉ 7 PALAVRAS | as peças **caem com mola** no topo do cartão, uma a cada ~0,22 s, com tique suave em cada uma. Em "palavras", uma **8ª peça em branco** tenta pousar, **quica na borda e cai** para fora do quadro | **inclina para cima**, da fita até o topo do cartão; empurra de leve na 7ª peça |
| 11,60–15,20 | "E legenda palavra por palavra: tem gente vendo sem som." | karaokê: E LEGENDA · PALAVRA POR PALAVRA · TEM GENTE · VENDO SEM SOM | **a legenda vira a protagonista**: o bloco karaokê cresce até ~1,5× enquanto a câmera desce até ela. Em "sem som", um **ícone de alto-falante de papel** é carimbado ao lado e cortado por um traço de tinta. A **música cai** (~−8 dB por 0,8 s; a voz segue, sem silêncio) e só a legenda "fala" | **push-in** descendo até a zona da legenda |
| 15,10–15,40 | (fim de "som" e respiro) | **wordmark ClipeiAKI** | o wordmark real (ícone + "ClipeiAKI") **se monta na barra inferior do cartão** (≥ 6 quadros de montagem visível), pronto **≥ 250 ms antes** de a marca ser falada. Não fica nenhuma legenda em cima | começa a **recuar**: a legenda é vista sentada no cartão, sobre a barra da marca |
| 15,40–18,40 | "O Clipei Aqui já legenda seus cortes assim." | wordmark na barra · karaokê: JÁ LEGENDA · SEUS CORTES ASSIM | o cartão inteiro (fogo + legenda karaokê + barra da marca) vira o "corte pronto". Nada na trilha embaixo de "Clipei Aqui" (sem hit, sem SFX) | **recuo** contínuo até o cartão ocupar ~75 % do quadro, com leve inclinação 3D |
| 18,40–21,80 | "Trinta ganchos no Kit do Corte, link na bio." | capa: **KIT DO CORTE** · carimbo **30 ganchos** · ícone + "Uma marca Eclyss" (pequeno, acima dos 18 % inferiores) · karaokê: 30 GANCHOS · NO KIT · DO CORTE · LINK NA BIO | o cartão **vira em 3D** (hit 3, swoosh) e mostra o verso: a capa de papel do Kit do Corte, com a borda no gradiente da marca. O carimbo "30 ganchos" bate em "Trinta". Em "link na bio", uma **seta de tinta se desenha** da capa para o alto do quadro, onde fica a bio no perfil. **Sem a palavra "grátis"** | acompanha a virada com um leve orbit e depois empurra devagar para a capa |
| 21,80–23,60 | "Senão… já sabe." | karaokê: SENÃO… JÁ SABE | o cartão **vira de volta** para a frente, de novo o céu escuro do começo, e **um novo pavio acende** na borda de cima (faísca) | sobe e aproxima, rumo ao enquadramento do quadro 0 |
| 23,60–26,00 | (sem voz) | nenhum | **costura do loop**: o pavio novo começa a correr e o dedo de papel volta a entrar pela borda de baixo. O **último quadro ≈ o quadro 0** (pavio na posição 0 %, mesma câmera). A trilha resolve num acorde sustentado e decai até ≤ −24 dBFS. A imagem **não para** | **push lento e contínuo** até o fim; nunca congela e nunca corta seco |

Hits (`qa.hits`): ~2,25 s (peteleco, `contact`), **~2,85 s (estouro, `appear`, o momento)**, ~18,40 s (virada, `contact`). Na palavra "Abre", usar `vo.carve_db` para o hit ser dono do ataque. Limpar a cama 0,18 s antes de cada hit.

## 4. Por que este pilar e este ângulo
- **P2 com a sugestão de gancho**, mantida. É útil sem o produto. O vídeo **executa as três dicas enquanto as ensina** (abre num gancho de 7 palavras, mostra o pico, legenda palavra por palavra), então a legenda prova o produto sem trecho de UI. O ROUND2_REPORT §4 aponta o "screenshot animado" como a maior fraqueza.
- Não precisa de material de terceiros nem do Live Monitor (o portão G3, sobre gravar lives da Twitch, continua aberto) e leva ao e-mail, não ao checkout (G1–G4).
- O **pavio** resolve a fraqueza das fotos de fogos na rodada 2 (um "momento" sem motivo). Aqui o fogo **é** o pagamento de uma contagem de 2 s que o gancho abriu: o espectador espera o pavio acabar, e o estouro chega na hora em que ele passaria o vídeo.
- A marca **aparece antes de ser falada** (15,1 s → 15,75 s), outra correção do ROUND2_REPORT §4.
- O P1 (antes → depois) ficou de fora como primeira peça porque precisa de um trecho de live com direitos liberados, que ainda não temos.

---
**Candidato a Learning (hipótese a testar; não registrado no doc de contexto até o dono aprovar com evidência):** peças P2 que executam a própria dica na tela (gancho de 7 palavras + contagem visível de 2 s + legenda karaokê) têm retenção de 3 s e salvamentos por 1.000 views maiores que os filmes P5 de anúncio (A/B/C da rodada 2) publicados como orgânico. Evidência necessária: métricas por plataforma da 01 contra a média de A/B/C, na mesma janela de 72 h, com ≥ 300 views por plataforma em cada peça.
