# Product Marketing Context — ClipeiAKI

**Document version:** v1
**Last updated:** 2026-11-29

> Rascunho automático a partir de fontes verificadas do repositório EclyssAI/ClipeiAKI-Eclyss @ da829f9:
> `config/plans.yaml`, `docs/MATRIZ_PROMESSAS_2026-11-25.md`, `docs/CORRECAO_FUNIL_2026-11-24.md`, `docs/LAUNCH_CHECKLIST.md`,
> `docs/RISCOS_JURIDICOS.md`, texto público de `landing/index.html`. Tudo que não estava nessas fontes está marcado **[LACUNA]**.
> Regra de ouro: só prometer o que a Matriz de Promessas marca como **Existe**.

## Product Overview
**One-liner:** "A live acaba. O corte fica." — transforma lives e gravações em cortes verticais com edição e legendas, prontos para as redes.
**What it does:** acompanha lives da Twitch (Live Monitor) ou recebe uma gravação, seleciona os momentos fortes, enquadra na vertical, legenda e entrega MP4 vertical para o criador revisar, aprovar e baixar. O processamento roda no PC do cliente (motor local) com o Claude ou o Codex dele conectado.
**Product category:** ferramenta de cortes / clipador automático para lives (como o público busca: "fazer cortes da live", "clipador", "cortes para TikTok/Reels/Shorts").
**Product type:** SaaS B2C (criadores), web app + motor local.
**Business model:** só pago, assinatura mensal com renovação automática, cancela quando quiser; pagamento na Cakto (Pix e cartão) + R$ 0,99 de taxa de serviço no checkout. **Não existe teste grátis nem plano gratuito.**
| Plano | Preço | Destaques verificados |
|---|---|---|
| Creator | R$ 49,90/mês | 30 projetos e 600 min de envio/mês; vídeos até 90 min / 2 GB; 6 cortes por projeto; Live Monitor até 3 lives ao mesmo tempo; estilo Clássico com @ e barra de progresso |
| Creator Studio | R$ 69,90/mês | 60 projetos e 1.500 min/mês; vídeos até 180 min / 4 GB; 10 cortes por projeto; Live Monitor até 10 lives; estilos Neon/Impacto/Minimal, selo, figurinha, logo, cor do canal, transições, efeitos sonoros, zoom no pico, Biblioteca de recursos |
Franquias de Live Monitor (60 h/150 cortes; 200 h/500 cortes) estão marcadas como **PROPOSTA** em `plans.yaml` — não anunciar os números até aprovação comercial.

## Target Audience
**Target companies:** criadores individuais (B2C). Streamers de Twitch que fazem lives longas (games, GTA RP, Just Chatting) e criadores com gravações/VODs paradas. Secundário: clipadores que editam cortes para streamers **com autorização** do canal.
**Decision-makers:** o próprio criador (paga do bolso; ticket baixo).
**Primary use case:** aproveitar os melhores momentos de horas de live como cortes verticais sem editar à mão.
**Jobs to be done:**
- "Quando a live acaba, quero ter cortes prontos enquanto o assunto ainda está quente."
- "Quero transformar as gravações que já tenho em conteúdo para TikTok/Reels/Shorts."
- "Quero padronizar enquadramento, legenda e identidade dos meus cortes sem refazer tudo."
**Use cases:**
- Live Monitor acompanhando a live da Twitch e separando cortes durante a transmissão.
- Upload de VOD antigo → vários cortes de uma vez.
- Studio: cortes com a cor/logo do canal.

## Personas
B2C — uma persona principal e uma secundária.
| Persona | Cares about | Challenge | Value we promise |
|---|---|---|---|
| Streamer pequeno/médio (faz live 3–5×/semana) | crescer fora da Twitch, constância | sem tempo/energia para editar depois de horas de live | cortes verticais legendados prontos para revisar e postar |
| Clipador autorizado | volume e padrão | cortar à mão várias lives | Live Monitor em 3/10 lives ao mesmo tempo, revisão e download em lote |

## Problems & Pain Points
**Core problem:** o melhor momento acontece no meio de horas de live; editar depois é cansativo e atrasa, e o corte "esfria".
**Why alternatives fall short:**
- Editar à mão (CapCut etc.): repetitivo, cai sobre quem já está cansado da live.
- Pagar editor/clipador: custo recorrente e dependência de terceiros.
- Ferramentas genéricas de "vídeo longo → cortes": [LACUNA: comparação verificada com concorrentes].
**What it costs them:** horas por semana; momentos que nunca viram conteúdo.
**Emotional tension:** "eu sei que aquilo dava um corte" — culpa/frustração de perder o momento; cansaço pós-live.

## Competitive Landscape
**Direct:** ViceScale (referência citada no README; clipador com MCP para Claude) — [LACUNA: preços e fraquezas verificados].
**Secondary:** ferramentas de IA de cortes de vídeo longo (ex.: Opus Clip, Vizard, Klap) — [LACUNA: não comparadas nesta sessão; não citar em anúncio sem verificação datada].
**Indirect:** editar manualmente no CapCut; contratar clipador/editor.

## Differentiation
**Key differentiators (verificados):**
- Live Monitor: acompanha lives da Twitch ao vivo (3 ou 10 simultâneas).
- Legenda no estilo de corte (karaokê, destaque) + revisão antes de sair: "Nenhum corte sai sem você ver".
- Processa no PC do cliente com o Claude/Codex dele (sem custo de API para o cliente além do que já tem).
- Studio: identidade do canal nos cortes (cor, logo, estilos, transições, efeitos, zoom no pico).
**How we do it differently:** da live ao corte pronto, sem upload manual de horas de vídeo quando se usa o Live Monitor.
**Why that's better:** encurta o intervalo entre o momento e a publicação.
**Why customers choose us:** [LACUNA: ainda sem clientes pagantes comprovados — ver Goals].

## Objections
| Objection | Response (só fatos) |
|---|---|
| "Preciso de PC bom?" | Roda no seu computador (8 GB de RAM) com o seu Claude ou Codex conectado — dizer ANTES da compra. |
| "Não tem teste grátis?" | Assinatura mensal, cancele quando quiser; mostrar demonstração real (antes/depois) e o vídeo "Como usar". |
| "Posta sozinho nas redes?" | Ainda não. O corte sai em MP4 vertical; você publica onde quiser. |
| "Vou ganhar seguidores/dinheiro?" | Não prometemos alcance: a ferramenta acelera a produção; alcance depende do conteúdo e da constância. |

**Anti-persona:** quem quer editar quadro a quadro; quem procura promessa de ganhos; quem quer curso de edição; quem quer cortar canais de terceiros sem autorização.

## Switching Dynamics
**Push:** cansaço pós-live, momentos perdidos, horas de edição manual.
**Pull:** cortes saindo da própria live; legenda e identidade padronizadas.
**Habit:** "eu mesmo edito no CapCut"; "um dia eu corto".
**Anxiety:** instalar motor no PC, conectar Claude/Codex, pagar sem testar, risco de o corte ficar ruim.

## Customer Language
**How they describe the problem:** [LACUNA: sem entrevistas/reviews coletados]. Hipóteses da landing: "aquilo dava um corte", "o assunto já mudou", "a edição fica para depois".
**How they describe us:** [LACUNA].
**Words to use:** live, corte, momento, vertical, legenda, revisar, aprovar, baixar, "sua live rende cortes".
**Words to avoid:** "viralizar garantido", "publica sozinho/automático nas redes" (não existe), "grátis/teste grátis" (não existe), "IA mágica", números de franquia marcados como PROPOSTA, urgência artificial (pop-up de 30 min foi removido por decisão do proprietário).
**Glossary:**
| Term | Meaning |
|---|---|
| Corte | trecho curto vertical (9:16) com legenda, extraído da live |
| Live Monitor | acompanha lives da Twitch e separa cortes ao vivo |
| Motor | programa que roda no PC do cliente e faz o processamento |
| Creator / Creator Studio | os dois planos pagos |

## Brand Voice
| Attribute | Means | Doesn't mean | Example line |
|---|---|---|---|
| Direto | frase curta, verbo de ação | grosseiro | "A live acaba. O corte fica." |
| Honesto | diz o que entrega e o que não | modesto demais | "Preferimos dizer o que entregamos a prometer o que não depende de nós." |
| Próximo do criador | fala a língua de quem faz live | gíria forçada | "O inimigo não é a falta de talento. É o relógio." |
| Concreto | mostra o processo e o antes/depois | jargão técnico | "Do bruto ao corte." |

**Tone by context:**
- Support: calmo, passo a passo, sem culpa no usuário.
- Launch: energia de live ("o corte fica"), sem escassez falsa.
- Errors: diz o que aconteceu e o próximo passo.
- Sales: fatos + requisitos antes da compra.
- Social: ritmo de corte (gancho ≤ 7 palavras, legenda karaokê), regras do `/viralizei`.
**Terms we own:** "Sua live rende cortes", "A live acaba. O corte fica.", "Na mesa de revisão".
**Never use (and why):** "publicação automática" (não existe); "grátis" (não existe); promessas de ganho (anti-persona e risco de consumidor); imagens de streamers de terceiros (política do produto + risco jurídico J1).

## Proof Points
**Metrics:** [LACUNA — sem métricas de clientes]. Fatos de produto: 3/10 lives simultâneas; até 6/10 cortes por projeto; vídeos de até 90/180 min.
**Customers:** [LACUNA].
**Testimonials:** [LACUNA — coletar dos primeiros assinantes com autorização].
**Value themes:**
| Theme | Proof |
|---|---|
| Tempo | demonstração real antes/depois na landing |
| Controle | revisão obrigatória antes do download |
| Identidade (Studio) | estilos, cor e logo do canal |

## Goals
**Business goal:** primeiras assinaturas pagas e recorrência (Creator → Studio).
**Conversion action:** assinar o Creator ou o Studio na Cakto (landing `clipeiaki.vercel.app` → checkout Cakto → conta no app `clipeakiapp.vercel.app/app/criar-conta`).
**Current metrics:** [LACUNA]. Funil **não declarado pronto para vendas** em 24/11: falta comprovar compra real → webhook → e-mail (Brevo) → plano ativo; P0 jurídicos abertos (dados da empresa, parecer Twitch J1, encarregado LGPD J3).

## Paid Ads (optional)
**Target CPA / ROAS:** [LACUNA]. Referência: ticket R$ 49,90–69,90/mês → CPA precisa caber em ~1–2 mensalidades até haver dado de retenção.
**Hard floor:** [LACUNA].
**Monthly budget and daily variance:** [LACUNA — nenhum gasto autorizado].
**Conversions that count:**
| Action | Means | Value | Feeds bidding? |
|---|---|---|---|
| Purchase (Cakto) | assinatura aprovada | R$ 49,90 / 69,90 | sim, quando o rastreio estiver validado |
| Lead | e-mail captado com consentimento | [LACUNA] | não |
**Known tracking weaknesses:** pixel da Meta só na landing e só com consentimento; checkout é externo (Cakto) → compra precisa voltar por webhook/UTM.
**Agent may:** read, compare, flag, draft, recommend.
**Agent may not (without approval):** change budgets or bids, pause or launch, edit tracking, publish ads.

## Learnings
*Decisions and tested lessons. Newest first.*
| Date | Learning | Evidence | Applies to | Status |
|---|---|---|---|---|
| 2026-11-25 | Só prometer o que a Matriz marca como "Existe"; publicação automática fica "Ainda não" | `docs/MATRIZ_PROMESSAS_2026-11-25.md` | copy, ads, emails, social | active |
| 2026-11-24 | Sem escassez artificial (pop-up de 30 min removido por decisão do proprietário) | `docs/CORRECAO_FUNIL_2026-11-24.md` | offers, cro, ads | active |
| 2026-11-24 | Requisito (PC 8 GB + Claude/Codex) dito antes da compra | landing `#planos` e FAQ | copy, cro, emails | active |
| 2026-11-29 | Anúncios não mostram streamers de terceiros; vídeos de anúncio usam UI real + assets licenciados | Motion Director rodada 2 | ads, social, video | active |

## Changelog
- v1 (2026-11-29) — Initial context, auto-drafted from verified repo sources; gaps marked [LACUNA].
