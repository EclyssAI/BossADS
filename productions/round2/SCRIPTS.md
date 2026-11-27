# Rodada 2 — roteiros narrados (ElevenLabs) + `/viralizei`

Voz: **Marcio — Viral Hook Narrator** (ElevenLabs `eleven_v4`, PT-BR), uma voz de marca única. A marca é escrita foneticamente no texto falado ("Clipei Aqui") porque "ClipeiAKI" saía "Clipei a Kai"; na tela continua ClipeiAKI.
Takes escolhidas (`_vo/`): A_take1, B2_take2, C2_take2. Tempos por palavra: `_vo/words.json` (Whisper local, sem custo extra).
Claims: só o verificado no produto/UI real. "3 horas" e "10 cortes por vídeo" são do plano Studio — por isso a narração usa "horas de live" e "vários cortes" (neutros ao plano).

## Como o `/viralizei` foi aplicado a anúncio
| Regra viralizei | Aplicação |
|---|---|
| Cold open: 1,5–2,5 s iniciais = o clímax | A abre no pico do chat ("CLIPA ISSO!"); B abre com "LIVE" ocupando a largura; C abre já em movimento sobre a fita |
| Gancho ≤ 7 palavras em 0–3 s | A "Esse momento quase se perdeu!" (5) · B "Live inteira? Vira vários cortes!" (5) · C "Toda live guarda um momento." (5) |
| Estrutura gatilho → contexto → escalada → reação → payoff | gancho → "horas de live" → o produto acha/corta/legenda → você aprova/baixa → "Sua live rende cortes" |
| Legenda karaokê (palavra falada em amarelo e maior), legível sem som | a própria narração vira legenda no estilo de legenda do ClipeiAKI (Inter 900, contorno, #FFD400) — e isso demonstra o produto |
| Ritmo visual: alternar zoom entre trechos, nada parado > 1 s | punch-ins nas palavras-chave; nenhum plano parado |
| Loop: final emenda no início | o último segundo volta à composição do primeiro quadro (seam) |
| Sem silêncio > 1 s, −14 LUFS, 30 fps | gates G2/G3 + narração contínua |
| (pedido do dono) **nunca terminar em corte seco** | último segundo em movimento contínuo + trilha que resolve num acorde com cauda; gate G8 mede isso |

## A — "Esse momento quase se perdeu" (19 s, voice-led, colagem + UI real)
> Esse momento quase se perdeu! Horas de live... e o melhor dura segundos. O ClipeiAKI encontra os momentos fortes, corta na vertical e legenda pra você. Você só revisa, aprova... e baixa. Sua live rende cortes. ClipeiAKI.

## B — "Live inteira?" (16 s, 120 BPM, music-led + VO)
> Live inteira? Vira vários cortes! Envia o vídeo. Ele acha os picos. Corta na vertical. Legenda sozinho. Você aprova. E baixa em MP4. ClipeiAKI. Sua live rende cortes.

## C — "Toda live guarda um momento" (19 s, 3D cinematográfico)
> Toda live guarda um momento. Ele passa rápido... e some no meio de horas de vídeo. O ClipeiAKI acha esse momento, corta... e entrega na vertical, com legenda. Revise. Aprove. Baixe. Sua live rende cortes.
