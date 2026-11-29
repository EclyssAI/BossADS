# Relatório da rodada 2 — ECLYSS Motion Director

Data: 2026-11-29 · Produto: **ClipeiAKI** · Formato: 9:16, 1080×1920, 30 fps, 16–17,6 s por filme.
Status: **aguardando sua aprovação**. Nenhum anúncio definitivo foi produzido, nada foi publicado, nenhum serviço foi contratado e o SaaS não foi alterado.

## 1. O que você pediu nesta rodada e o que foi feito
| Pedido | Feito |
|---|---|
| PhotoCraft liberado | instalado e funcionando (CLI, ~0,5 s por edição encadeada, ida e volta em PSD); nesta rodada as fotos tiveram só ajustes leves (recortes 9:16/16:9, contraste, saturação) — o potencial de colagem em camadas ainda não foi explorado |
| Acessar o repositório EclyssAI/ClipeiAKI-Eclyss | lido **somente leitura**; o app `web/` foi executado **localmente** (banco SQLite isolado fora do repo) só para capturar as telas reais — nenhum arquivo do SaaS foi alterado; o servidor local já foi desligado |
| Trilha composta/autoral | trilha própria por filme, escrita na grade de tempo (seções, kick, baixo, pad, pluck), sem samples de terceiros |
| Mais de 10 s de direção | 3 filmes novos: A 17,6 s · B 16,0 s · C 17,6 s |
| Narração ElevenLabs | voz única de marca (Marcio — Viral Hook Narrator, `eleven_v4`, PT-BR); "ClipeiAKI" escrito foneticamente no texto falado. Gasto desta frente: ~1.710 caracteres; a conta mostra 32.644 de 40.000 no ciclo atual |
| Nunca terminar com corte seco | novo gate **G8** (imagem ainda em movimento nos últimos 0,5 s + áudio decaindo até o fim); os 3 filmes passam. A e B terminam emendando no primeiro quadro (loop); **C ainda não** — termina no cartão da marca |
| Regras `/viralizei` | cold open no clímax, gancho ≤ 7 palavras em 0–3 s, legenda karaokê no estilo do próprio ClipeiAKI, nada parado > 1 s, −14 LUFS, final que emenda no início (tabela em `productions/round2/SCRIPTS.md`) |

Assets: telas **reais** do ClipeiAKI (`productions/round2/_ui/`) e fotos reais licenciadas (fogos de artifício, CC BY 2.0, Colin and Sarah Northway — créditos e alterações em `productions/round2/_assets/CREDITS.md`). Nenhum streamer, gameplay ou marca de terceiros.

## 2. Resultados — notas honestas
Cada versão foi revisada por um subagente revisor **novo e independente** (não produziu o filme), com o mesmo rubric ponderado (Conceito 15, Movimento 20, Câmera 10, Composição 15, Tipografia 10, Som 15, Produto/CTA 10, Técnico 5). Revisores diferentes variam ±1–2 pontos entre si. As notas medem **ofício**, não previsão de alcance.

| Filme | Histórico de notas | Versão atual |
|---|---|---|
| A — "Esse momento quase se perdeu" (voz + colagem + UI real) | v1 62,5 → v2 68,3 → v3 69,5 → v4 69,3 → **v5 68,8** | todos os gates passam |
| B — "Live inteira?" (120 BPM, música + voz) | v1 63 → v2 58,5 → v3 62,3 → **v4 62,0** (≈ 63,3 com a correção de grade) | v4b: **todos os gates passam** (9/9 cortes na grade; saída do loop sem "pentes") |
| C — "Toda live guarda um momento" (3D cinematográfico, Three.js) | v2 ≈55 → **v3 60,0** (≈ 62 com a correção da legenda sobre o logo) | v3b: **todos os gates passam** (legenda sai no quadro em que o logo pousa) |

Rodada 1 (para comparação): 59,3 / 58,5 / 58,8.

Arquivos: `productions/round2/A-momento/out/final.mp4` · `productions/round2/B-live-inteira/out/final.mp4` · `productions/round2/C-cinematic/out/final.mp4`. Roteiros e aplicação do `/viralizei`: `productions/round2/SCRIPTS.md`. Lições aprendidas (24 itens): `.claude/skills/motion-director/references/11-lessons-log.md`.

### Veredito: **ainda não qualificado** para produção publicitária profissional (meta: 75)
Houve ganho real sobre a rodada 1 (+4 a +10 pontos), mas as notas **estabilizaram**: as últimas três versões de A ficaram em 69 ± 0,5 e B em 62–63. Correções pontuais (sincronia, níveis, transições) já não sobem a nota — o que falta é **reconstruir trechos inteiros**. Não arredondei nada para cima.

## 3. Medições (gates objetivos)
| | A v5 | B v4b | C v3b |
|---|---|---|---|
| Loudness / true peak | −14,1 LUFS / −1,8 dBTP | −14,2 LUFS / −1,9 dBTP | −14,3 LUFS / −2,2 dBTP |
| Voz sobre a música (RMS nas falas) | +12,6 dB | +13,3 dB | +12,4 dB |
| Sync dos hits (visual / áudio) | 4,51 s: +23 / +6 ms · 11,65 s: +17 / +12 ms · 15,8 s: −33 / +7 ms | 3,0: 0 / +13 · 5,5: +33 / +21 · 8,0: 0 / +11 · 10,5: 0 / +7 ms | 8,36 s: +7 / +11 ms · 12,48 s: +20 / +7 ms · 15,72 s: −20 / +6 ms |
| Movimento mecânico (G5, limite 15 %) | 0 % | 3,7 % | 5,4 % |
| Grade de batida (G7) | — (filme guiado pela voz) | 9/9 cortes (100 %) na v4b (era 8/9 na v4) | — |
| Final suave (G8) | passa (−52 dB nos últimos 100 ms) | passa (−65 dB) | passa (−65 dB) |

Evidências por filme em `productions/round2/<filme>/out/qa/` (`qa.json`, `sheet.jpg`, `energy.png`, `hit_*.jpg`).

## 4. O que ainda separa do nível estúdio (dos revisores, por impacto)
**A (68,8)**
1. **5,4–13,0 s (43 % do filme) parece screenshot animado**: layout da UI quase não muda, cabeçalho cortado no topo (5,9–6,6 s), faixa de legenda sobre os cards (6,6 e 11,7 s), duas legendas empilhadas em 10,2 s. → reconstruir com poucos planos de UI em tela cheia, push-ins no passo atual e uma transição dentro do quadro.
2. **A marca é falada antes de aparecer** (voz diz "ClipeiAKI" em ~15,05 s; logo em 15,8–15,9 s) e um hit da trilha em 15,0 s fica embaixo da palavra.
3. **O gancho (0,83 s) é um clarão de 1 quadro**; o fogo ocupa ~5 % do quadro — falta um push-in real no momento.

**B (62,0)**
1. **5,6–7,75 s**: uma foto suave e ruidosa segura 2,2 s, com 55 % de céu preto; "legenda sozinho" é ilustrado pela legenda do próprio filme, não pelo produto legendando.
2. **Aprovação (7,8–10,2 s)**: UI cortada nas laterais, cursor sobre "Baixar MP4", toast nos 4 % inferiores, miniaturas que não são da mesma noite.
3. **Saída em loop (15,0–15,45 s)** tinha "pentes" (cópias do logo) — corrigido na v4b (32 subamostras de motion blur em todo o trecho; conferido nos quadros 15,13 e 15,23 s).
4. Grade 11,3–12,8 s pesada no topo; drop só +2 dB sobre o corpo na mistura; CTA "Escolha seu plano" pequeno, não narrado, legível por ~1,1 s; "AKI" branco sobre coral com contraste 3,1:1.

**C**
1. **9,6–11,5 s, o meio desmonta**: corte pequeno sozinho no preto sob "NA VERTICAL", quase congelado em 11,2–11,47 s e **corte seco** para a tela do app em 11,5 s (a câmera deveria atravessar para dentro da tela); duas camadas de texto competindo em 11,0 s.
2. **4,7–8,2 s, ~3,5 s de energia baixa**: "o ClipeiAKI acha esse momento" é só um quadro clareando — o "achar" não vira um acontecimento visível.
3. **15,6–15,8 s, a legenda cobria o logo** (era a falha de sincronia do G4) — corrigido na v3b: a legenda sai no quadro em que o logo pousa (G4 passa, −20 ms).
4. A tela do app (11,5–14 s) fica plana, sem câmera; o cartão final dura 1,9 s quase parado; o gancho não diz "live" (sem AO VIVO, chat ou REC); o 3D roda em software (sem GPU), o que limita materiais e profundidade — *limite de ferramenta*.

**Limites comuns**: a trilha autoral é sintetizada e simples (pouca riqueza de timbre); a mistura é plana (LRA 1,6–3,4 LU); **ninguém (eu ou o revisor) consegue ouvir** — o som é avaliado por medições; zonas seguras das plataformas não foram testadas em aparelho; o CTA não tem destino verificado (não há URL confirmada).

## 5. Proposta para chegar a 75
1. **Reconstruir o capítulo de UI** (A 5,4–13 s; B 5,6–10,2 s) como cenas de produto em tela cheia: o ClipeiAKI realmente achando o pico, cortando o vertical e escrevendo a legenda sobre o corte — em vez de telas paradas com legenda por cima.
2. **Material de "live" melhor**: os fogos são o melhor asset licenciado que achei sem streamer; um trecho de live **com direitos liberados** (de vocês ou de um parceiro) muda o conceito dos três filmes.
3. **Mistura com arco**: drop de +4–6 dB, marca sem nada embaixo, CTA narrado.
4. Definir o **destino do CTA** (URL/oferta) para o fechamento.

## 6. Decisões que dependem de você
1. Aprovar (ou não) a qualificação — ou pedir a rodada 3 com a reconstrução acima antes de começar os anúncios definitivos.
2. Fornecer (se possível) trecho de live com direitos liberados.
3. Confirmar a URL/oferta do CTA.
