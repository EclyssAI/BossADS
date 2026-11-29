# Brief (Marketing Intelligence → Motion Director) · Funil 01 — "Seu corte morre nos primeiros 2 segundos"

Status: **rascunho para aprovação do dono**. Nada foi publicado, gasto ou alterado no SaaS. Roteiro, tempos e legenda: `SCRIPT.md` (mesma pasta). Texto do post: `copy.json`.

- **Produto / versão**: ClipeiAKI (marca Eclyss). Os fatos de produto vêm de `.agents/product-marketing.md` v1 (2026-11-29) e do repositório EclyssAI/ClipeiAKI-Eclyss @ da829f9 (somente leitura). É a primeira peça do funil (`docs/marketing/FUNIL_DE_VENDAS.md` v1). Pilar **P2: ofício de corte para streamer**. Etapa: **topo (Atenção)**, com saída para captura de e-mail.

- **Objetivo do vídeo** (1 frase): ensinar em 26 s as 3 regras dos primeiros segundos de um corte (abrir no pico, gancho de até 7 palavras na tela, legenda palavra por palavra), aplicando as três no próprio vídeo, e levar quem quer mais ao Kit do Corte pelo link da bio.

- **Público** (quem, onde assiste, com ou sem som): streamers pequenos e médios (live de 3 a 5 vezes por semana) e clipadores, no feed vertical do TikTok, do Reels e do Shorts, rolando com o polegar. Uma parte assiste **sem som**: o vídeo precisa funcionar mudo (legenda karaokê de toda a fala, gancho escrito em 0–3 s).

- **Mensagem única**: "Seu corte se decide nos primeiros 2 segundos: comece pelo pico."

- **O "momento"** (o que o espectador sente, um só): **o pavio chega ao fim e, em vez de o corte morrer, o fogo explode e ocupa a tela inteira; o dedo que ia passar o vídeo recua.** Acontece em **≈ 2,85 s**, na palavra "Abre". É o pagamento da contagem de 2 s que o gancho abriu. Precisa ser **grande**: a foto atravessa a moldura e cobre 100 % do quadro. É a correção direta do ROUND2_REPORT §4 (A), onde o fogo ocupava ~5 % do quadro e o gancho era um clarão de 1 quadro.

- **Protagonista e câmera (não é slide deck)**: um só protagonista, **o corte**, um cartão vertical de papel (9:16, cantos arredondados) num mundo de papel/colagem com profundidade (o feed). Uma câmera contínua do começo ao fim, **sem corte seco**: as mudanças de capítulo são movimentos (chicote, atravessar a moldura, recuar, inclinar para baixo e para cima, virar o cartão em 3D). Todo beat acontece no cartão ou em volta dele (pavio, foto, fita de tempo, peças de palavra, legenda, barra inferior, verso do cartão). Teste do slide: tapando o texto, nenhum quadro pode ser "cor chapada + cartão". Até 3 elementos com função por beat.

- **Claims verificados** (cada um com fonte):
  | Claim no vídeo/post | Fonte |
  |---|---|
  | "O ClipeiAKI já legenda seus cortes assim" (legenda palavra por palavra, com a palavra falada em destaque amarelo #FFD400) | `.agents/product-marketing.md:60` ("Legenda no estilo de corte (karaokê, destaque)"); Matriz de Promessas `clipeiaki-eclyss/docs/MATRIZ_PROMESSAS_2026-11-25.md:38` (legendas: **Existem**); código do render do cliente: `web/engine.py:176-178` → `web/studio.py:201-202` (estilo Clássico, `word: #FFD400`) e `web/studio.py:221-222` ("cores da legenda karaokê") |
  | "Kit do Corte" com "30 ganchos" (e 10 momentos de live que viram corte) | `docs/marketing/FUNIL_DE_VENDAS.md:94-97` (§4.1). **Ainda não existe**: precisa estar pronto antes da publicação (ver Restrições, bloqueio B1) |
  | Dicas de ofício (abrir no pico, gancho ≤ 7 palavras na tela, legenda da fala, porque tem gente vendo sem som) | são opinião de ofício, não promessa de produto; base: regras do `/viralizei` (`clipeiaki-eclyss/.claude/skills/viralizei/SKILL.md`, regra 2 e v0.5 itens 1 e 4) e o gancho de exemplo do P2 em `FUNIL_DE_VENDAS.md:67`. "Morre nos primeiros 2 segundos" é figura de linguagem: **nunca** sustentar com percentual inventado |
  | Assinatura "Uma marca Eclyss", paleta e fontes | `productions/qualification/_brand/brand.json` |

- **Claims proibidos**:
  - "publica sozinho", "posta automático", qualquer publicação nas redes (não existe: `.agents/product-marketing.md:72`; Matriz §1 linha 17);
  - "grátis", "de graça", "teste grátis", inclusive para o Kit (a palavra confunde com o produto, que não tem plano gratuito). Diga só "Kit do Corte, link na bio";
  - promessa de alcance, views, seguidores, viralização ou renda ("viraliza", "explode de views", "monetiza");
  - estatística de retenção sem fonte ("80 % saem em 2 s"), "IA mágica", urgência falsa ("só hoje", "últimas vagas");
  - **Live Monitor / Twitch / gravação de live**: fora desta peça. O portão G3 (parecer sobre a gravação de lives da Twitch) está aberto, e o P2 não precisa disso;
  - destaque de palavra-chave em **rosa** na legenda: no motor do cliente ele **não** é aplicado (Matriz §3, linhas 44-46). Mostrar só branco + palavra falada em amarelo;
  - preço, planos, checkout, números de franquia (PROPOSTA), menção a concorrentes.

- **CTA** (1 verbo + produto): **"Baixe o Kit do Corte" (link na bio)**. Na narração: "Trinta ganchos no Kit do Corte, link na bio." O destino é a **captura de e-mail**, não o checkout (regra dos portões G1–G4: `FUNIL_DE_VENDAS.md:28-29`). Esta peça não leva a checkout, por isso o requisito "PC 8 GB + Claude ou Codex" não entra no vídeo; ele aparece na página de captura e no e-mail do dia 4, antes de qualquer link de compra.

- **Formato(s) e duração**: 9:16 · 1080×1920 · **26,0 s** (aceitável de 22 a 28 s depois do alinhamento da voz) · 30 fps · −14 LUFS, ≤ −1 dBTP.

- **Canal(is)**: perfis da marca ClipeiAKI no TikTok, no Instagram Reels e no YouTube Shorts. A mesma peça vai às três redes, com título e descrição de `copy.json`. O handle `@ClipeiAKI` ainda **[verificar]**: as contas existem? (`FUNIL_DE_VENDAS.md` §12.2).

- **Tom / referências**:
  - Voz: **a mesma da rodada 2**, "Marcio — Viral Hook Narrator" (ElevenLabs `eleven_v4`, PT-BR), tag `[energetic]`. A marca vai escrita "Clipei Aqui" no texto falado e "ClipeiAKI" na tela. O `voice_id` sai de `creative_list_voices`, nunca da memória.
  - Legenda: o karaokê da rodada 2 no estilo do próprio ClipeiAKI (Inter 900, contorno preto de 10–11 px, palavra falada #FFD400 a ~1,12×, 2–3 palavras por bloco), com quantização por quadro (lição 4 da rodada 2).
  - Visual: colagem de papel recortado (stop-motion "de mesa": papel, tinta, tesoura), física com mola em tudo o que é objeto (pavio, dedo, peças, cartão), tipografia que atua.
  - Referências internas, só pelo ofício: `productions/round2/A-momento` (pegar a voz, o karaokê e a "mesma noite" das fotos; evitar o capítulo de UI e o fogo pequeno), `.claude/skills/motion-director/references/09-studio-decompositions.md` (pegar o ritmo e a câmera que atravessa a tela, nunca o conteúdo), `references/11-lessons-log.md` (aplicar todas as lições estruturais).
  - Som: trilha autoral da casa, guiada pela voz. Arco: cama do gancho 4–6 dB abaixo do corpo; o estouro de +4–6 dB no "momento"; uma queda da música (não silêncio) em "sem som"; resolução num acorde sustentado com cauda. 1 a 3 hits em eventos: o peteleco do dedo (~2,25 s), o estouro (~2,85 s, o hit principal; abrir espaço na voz com `vo.carve_db`) e a virada do cartão (~18,6 s). No máximo 10 SFX a cada 10 s. **Nada embaixo da palavra "Clipei Aqui".**

- **Assets obrigatórios**:
  | Asset | Caminho | Uso |
  |---|---|---|
  | Fotos dos fogos, a mesma noite (CC BY 2.0, Colin and Sarah Northway) | `productions/round2/_assets/fw_burst.jpg` (recorte 9:16 do **céu escuro**, sem a explosão verde, para o "começo morto"), `fw_burst_v.jpg` (o pico), `fw_flash_v.jpg`, `fw_clip3_v_raw.jpg`, `fw_clip2_v_raw.jpg` | começo morto, o estouro, os 3 punch-ins, miniaturas da fita de tempo. **Usar as versões `_raw`**: as outras têm legenda gravada ("QUE MOMENTO" etc.), o que empilharia legendas |
  | Créditos | `productions/round2/_assets/CREDITS.md` | atribuição na descrição (`copy.json`) |
  | Marca | `productions/qualification/_brand/logo-icon.svg`, `brand.json` (paleta; coral #ff795f só em formas, texto sobre papel em #d6452b), fontes `fonts/ArchivoBlack.woff` e `fonts/Inter.woff` (OFL) | wordmark na barra do cartão, capa do Kit, legenda |
  | Papel | procedural (código) **ou** `productions/qualification/_assets/bg_paper_light.jpg`, `strip_a.png`, `strip_b.png` (CC BY 2.0, Pink Sherbet Photography; se usar, acrescentar o crédito à descrição) | mundo de papel, fita de tempo |
  | Feitos em código | o pavio com faíscas (partículas), o **dedo de papel recortado** (silhueta genérica, sem pessoa real), a fita de tempo com forma de onda, as 7 peças de palavra, o ícone de alto-falante cortado, a capa do "Kit do Corte" (Archivo Black, gradiente de borda da marca), a seta de tinta | — |
  | Capturas de UI (`productions/round2/_ui/`) | **não usadas nesta peça, de propósito** | o ROUND2_REPORT §4 aponta os trechos de "screenshot animado" como a maior fraqueza; aqui o produto é provado pela própria legenda. As capturas ficam para o P1 |
  | Narração | gerada a partir de `SCRIPT.md` §1 | 1 geração (~343 caracteres). Só uma 2ª se o Whisper mostrar a marca mal pronunciada. Teto desta peça: 700 caracteres dos ~7.300 restantes. Conferir o saldo antes (`account_get_usage`) e baixar as takes na hora |

- **Restrições**:
  - **Direitos**: nenhum rosto de streamer, gameplay, chat real, logo da Twitch ou marca de terceiros. As fotos têm silhuetas de público de costas, sem identificação: os punch-ins centralizam o fogo, **nunca** as pessoas. Atribuição CC BY obrigatória (autor, licença, fonte, "editadas") na descrição. Trilha 100 % autoral; nenhuma música de biblioteca das plataformas.
  - **Zonas seguras**: nenhum texto nos 18 % inferiores, nos ~8 % superiores nem na faixa direita (~12 %) de botões do TikTok e do Reels. O karaokê fica no terço inferior (y ≈ 1.150–1.480 px). O gancho fica no terço superior/meio (y ≈ 300–1.000 px), com cada palavra ocupando ~90 % da largura útil.
  - **Final (regra do dono)**: nunca corte seco. Nos últimos 0,5 s a imagem continua em movimento e o áudio decai até ≤ −24 dBFS (gate G8). Último quadro ≈ primeiro quadro (costura do loop, ver `SCRIPT.md`). A marca e o CTA já foram montados antes (15,1 s e 18,6 s), então não há cartão final parado.
  - **Bloqueios de publicação** (a produção pode andar, a publicação **não**):
    - **B1**: o Kit do Corte existe de verdade, com 30 ganchos e 10 momentos.
    - **B2**: o link da bio leva a uma página de captura com 1 campo de e-mail, **caixa de consentimento LGPD separada** (sem marcação prévia) e descadastro em 1 clique. A página é alteração da landing (SaaS), então é proposta e depende da aprovação do dono.
    - **B3**: o evento `lead_signup` foi criado. Rastreio e UTM só com consentimento. UTM sugerida: `utm_source={tiktok|instagram|youtube}&utm_medium=organic&utm_campaign=funil01&utm_content=p2-dois-segundos`.
    - **B4**: as contas da marca estão conectadas e o dono aprovou explicitamente na conversa. Nenhuma postagem automática (`publish/scheduler.py`) sem essa aprovação.
  - **Publicação**: não passar esta peça pelo `pipeline/render.py` do canal de GTA. Ele acrescenta `hashtags_base` de GTA e "Segue o … 🔔", que seria um 2º emoji.
  - **Prazo**: nenhum definido pelo dono.

- **Critério de aprovação**:
  - Nota mínima **70/100** no rubric ponderado de `.claude/skills/motion-director/references/08-qa-and-scoring.md`, dada por revisor independente (`md-qa-reviewer`, nunca o autor).
  - Todos os gates objetivos do `tools/qa.py` passam (G1–G8 do QA; não confundir com os portões do funil).
  - `viralizei_check` do `copy.json` ≥ 70.
  - Checagem manual: gancho legível em 0–3 s **sem som**; marca na tela ≥ 250 ms antes de ser falada; o "momento" (2,85 s) cobrindo ≥ 90 % do quadro.
  - O vídeo pronto é entregue **no chat** pelo Motion Director.
  - Nota esperada no eixo "Produto e CTA": média. É uma peça de ofício, e o produto aparece só como "a legenda que você está vendo". O revisor deve julgar se dá para dizer em 1 frase "o ClipeiAKI legenda cortes palavra por palavra" e se o CTA leva ao Kit.
