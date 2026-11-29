# Relatório de qualificação — ECLYSS Motion Director

Data: 2026-11-27 · Produto piloto: **ClipeiAKI** (lives e gravações → cortes verticais com legenda) · Formato: 9:16, 1080×1920, 30 fps.
Status: **aguardando sua aprovação**. → Rodada 2 (narração, UI real, trilha autoral, 16–17,6 s): ver [`ROUND2_REPORT.md`](ROUND2_REPORT.md). Nenhum anúncio definitivo foi produzido, nada foi publicado, o SaaS não foi alterado.

## 1. Como o agente foi qualificado
Loop executado: pesquisa → decomposição de referência → implementação → render → auditoria → correção.

1. **Pesquisa**: 7 repositórios indicados (claude-motion-design, motion-director, claude-motion, HyperFrames, video-creator-skills, extreme-motion-design, ae-motion) lidos como fonte de ideias (não executados); páginas e vídeos das referências obrigatórias; School of Motion; ArtCraft (sua indicação).
2. **Decomposição medida** das referências (`tools/analyze_video.py`): cortes, duração de planos, energia de movimento, forma das curvas (ease-out/in/in-out/linear), câmera, paleta, tempo musical, loudness → `references/09-studio-decompositions.md`.
3. **Testes comparativos de stack** com a mesma cena → stack principal própria (seek(t) + Playwright + FFmpeg + Three.js), HyperFrames como secundária, Remotion só com licença, Motion Canvas rejeitado, Blender sob demanda (`references/10-toolchain.md`).
4. **Correção de rumo pela sua revisão**: a 1ª versão usava cenas vetoriais próprias e ficou genérica. Refiz os três filmes com **assets reais** (fotos licenciadas do Wikimedia Commons, recortes, papel rasgado, colagem, grade na paleta da marca).
5. **QA objetivo** (gates G1–G7) + **revisão independente** por subagente que não produziu os filmes, em cada iteração.

## 2. Resultados
### Veredito: **ainda não qualificado** para produção publicitária profissional
Os três filmes passam em **todos os gates objetivos**, mas a revisão independente final (subagente `md-qa-reviewer`, que não produziu os filmes) dá **59,3 / 58,5 / 58,8** — faixa "não aprovável" (< 60), abaixo da meta de 75. Não arredondei nada para cima.

| | 01 Product Reveal (10 s) | 02 Beat Sync (15 s, 120 BPM) | 03 Cinematic 3D (10 s) |
|---|---|---|---|
| Arquivo | `productions/qualification/01-product-reveal/out/final.mp4` | `…/02-beat-sync/out/final.mp4` | `…/03-cinematic-3d/out/final.mp4` |
| Gates G1–G6 (+G7) | PASS | PASS (G7 93,3 % dos cortes na grade) | PASS |
| Loudness / true peak | −14,2 LUFS / −1,2 dBTP | −14,5 LUFS / −1,7 dBTP | −14,1 LUFS / −1,2 dBTP |
| Sync visual/áudio dos hits | 3,0 s: 0 / +7 ms · 5,4 s: +33 / +10 ms · 8,4 s: 0 / −18 ms | 4,0/8,0/12,0/14,0 s: 0 ms visual; áudio +5…+16 / −22 ms | 5,0 s: 0 / +4 ms · 8,4 s: +33 / −18 ms |
| Movimento mecânico | 0 % | 0 % | 8,3 % |
| Determinismo (2 renders, framemd5) | idêntico | idêntico | idêntico |
| Render (4 CPU, sem GPU) | 1,1 s/quadro (6 subframes) | 0,7 s/quadro | 2,4 s/quadro (WebGL software, 4 subframes) |
| Revisão independente | v2 59,5 → **final 59,3** | v2 ≈61 → **final 58,5** | v1 57 → **final 58,8** |
| Melhor trecho (revisor) | 0–3 s: colagem viva, chat no pico, lâminas cortando | gancho com palavras em largura total; os 4 passos reais do produto | 0–5,4 s: voo, grua, zenital, luz prática, corte das lâminas — "o melhor trecho dos três" |

Iterações executadas (render → QA → revisão → correção): Teste 1: 6 versões; Teste 2: 3; Teste 3: 3. Cada correção está registrada em `.claude/skills/motion-director/references/11-lessons-log.md` e nos commits.

Evidências por filme: `out/qa/qa.json` (medições), `sheet.jpg` (folha de contato), `energy.png` (energia de movimento × cortes × hits), `hit_*.jpg` (12 quadros em volta de cada hit).

## 3. Comparação com as referências (o que ainda separa do nível estúdio)
Do revisor final, por impacto (marcado se é ofício ou limite de ferramenta/asset):
1. **Card/mockup no vazio** nos três filmes (F1 3,8–8,3 s; F2 8–14 s; F3 6,0–6,9 s e fechamento). O payoff precisa ocupar o quadro ou acontecer dentro de um mundo — *ofício*.
2. **Falta verdade de produto na tela**: nenhum filme mostra o ClipeiAKI de fato (editor, legenda, revisar e baixar); a "live" é foto de estrada/cidade — *em boa parte limite de asset* (sem captura real da UI; política proíbe streamers/gameplay de terceiros). Referências como Oyé e Ordinary Folk vencem justamente por mostrar a ação real do produto em escala de feed.
3. **Estrutura de deck** no Beat Sync 4–8 s (4 capítulos com layout idêntico) — *ofício*; o Oyé troca tudo dentro do quadro com morphs.
4. **Arco sonoro**: gancho do F1 muito baixo (≈ −29 LUFS momentâneo), drop do F2 só ≈ +1 dB sobre o build, cauda do F2 cortada, SFX demais no F1 — *ofício* (níveis estão na timeline); a pouca riqueza de timbre da trilha sintetizada é *limite de ferramenta*.
5. **Fechamentos fracos**: F3 sem CTA/assinatura; montagem do logo rápida demais para ser lida; lockups pequenos — *ofício*.
6. **Movimento "pisca e para"** (F2) e vai-e-volta de câmera (F3) — falta movimento secundário entre os beats — *ofício*.
7. Tipografia passiva no F3; título cortado e contraste do coral no F1 — *ofício*.
8. Materiais 3D genéricos e acabamento "mole" — *em parte limite* (render por software, sem GPU/Blender Cycles em tempo útil).

Observação: o revisor apontou "riser começando no hit"; no motor de áudio o riser listado no tempo do hit **termina** nele (`audio_engine.py`: risers END on the event). Vale tornar isso explícito na timeline (campo `ends_at`) para evitar a leitura errada — registrado como melhoria.

O que, segundo o revisor, leva cada filme a 65–70: F1 com a ação do produto em tela cheia em 3,8–8,3 s e gancho a −19/−20 LUFS; F2 com morphs dentro do quadro e layouts diferentes em 4–8 s e um drop que suba 4–6 dB; F3 sem o recuo de 5,9–6,9 s e com CTA, assinatura e marca montada de verdade. **Chegar a 75 depende do item 2: material real do produto.**

## 4. Limitações honestas
- **Áudio**: trilha e SFX são sintetizados (licença limpa, sincronia exata, −14 LUFS), mas a trilha é simples; nenhum revisor (eu ou o subagente) consegue *ouvir* — o som foi avaliado por medições (loudness, true peak, onsets, sincronia) e pelo desenho da timeline.
- **Assets**: fotos reais genéricas de banco aberto (rastros de luz, palmeiras, setup RGB, papel). Não há captura da UI real do ClipeiAKI nos filmes: a UI do app exige login/plano pago e a landing mostra gameplay de terceiros com streamer (política do produto: não mostrar streamers). Para os anúncios, o maior ganho virá de **capturas reais da UI** e de **footage liberada** de um parceiro.
- **3D** roda em renderização por software (SwiftShader): sem GPU, sem DOF físico, sem path tracing; Blender Cycles ficou em ~18 s/quadro.
- **ArtCraft/PhotoCraft**: baixado, documentado e integrado ao fluxo como editor preferencial, mas **não executado** — o sistema de permissões bloqueou rodar o binário baixado (a release não trazia arquivo de checksum para verificação). Precisa da sua liberação.
- Notas são de **ofício** (craft) contra o rubric e as referências; **não** são previsão de alcance ou viralização.

## 5. Decisões que dependem de você
1. Aprovar (ou não) a qualificação para iniciarmos os anúncios definitivos.
2. Liberar a execução do PhotoCraft (ArtCraft) baixado.
3. Fornecer capturas reais da UI do ClipeiAKI (ou uma conta de teste) e, se quiser, footage com direitos liberados.
4. Trilha: manter sintetizada ou licenciar/compor para os anúncios.
