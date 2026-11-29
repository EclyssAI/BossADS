# Funil de vendas — ClipeiAKI

Versão 1 · 2026-11-29 · Dono: agente **Marketing Intelligence** (`.claude/agents/marketing-intelligence.md`)
Base factual: `.agents/product-marketing.md` (contexto de produto, com fontes) · Peças de vídeo: agente **Motion Director**.
Status: **proposta para aprovação**. Nada foi publicado, nenhum serviço foi contratado, o SaaS não foi alterado.

## 0. Resumo em 60 segundos
- **Produto:** assinatura mensal, só paga (Creator R$ 49,90 · Studio R$ 69,90), sem teste grátis, requisito de PC 8 GB + Claude/Codex.
  Isso define o funil: o visitante precisa **ver o resultado antes de pagar** e saber o requisito **antes** do checkout.
- **Três apostas:**
  1. **Conteúdo que demonstra o produto** (o próprio corte é o anúncio) nos perfis da marca em TikTok, Reels e Shorts, produzido em
     esteira pelo Motion Director + regras do `/viralizei`.
  2. **Programa de streamers parceiros**: o streamer autoriza por escrito, a marca publica cortes dele com crédito; ele ganha alcance
     e vira o primeiro cliente e a primeira prova social. Resolve, de quebra, o risco de usar conteúdo de terceiros sem autorização.
  3. **E-mail como ponte** entre a atenção e a compra: isca gratuita útil para streamer → sequência de 5 e-mails → assinatura; depois
     da compra, onboarding até o **primeiro corte aprovado em 48 h** (é isso que segura a assinatura no 2º mês).
- **Métrica-norte:** assinaturas ativas pagas (MRR). **Indicador antecipado:** assinantes com ≥ 1 corte aprovado na semana.
- **Antes de colocar tráfego** (orgânico ou pago) há 5 portões abertos (§1). O conteúdo orgânico pode começar já; a venda ativa espera os portões.

## 1. Portões antes de vender (bloqueios reais, do próprio repositório)
| # | Portão | Situação | Fonte |
|---|---|---|---|
| G1 | Compra real comprovada: Cakto → webhook → e-mail (Brevo) → plano ativo → acesso | **não comprovado** | `docs/CORRECAO_FUNIL_2026-11-24.md` |
| G2 | Dados da empresa e revisão jurídica dos Termos | ⛔ pendente | `LAUNCH_CHECKLIST.md` P0-11 |
| G3 | Parecer sobre gravação de lives da Twitch (streamlink) — o Live Monitor é o principal diferencial | ⛔ pendente | `RISCOS_JURIDICOS.md` J1 |
| G4 | Canal do titular / encarregado LGPD publicado | ⛔ pendente | `RISCOS_JURIDICOS.md` J3 |
| G5 | Números de franquia do Live Monitor aprovados (hoje "PROPOSTA") | pendente | `config/plans.yaml` |
**Regra:** com G1–G4 abertos, o funil roda até a captura de e-mail (topo + meio) e **não** empurra para o checkout em escala nem
usa mídia paga. Anunciar franquias só depois de G5.

## 2. Mapa do funil
```mermaid
flowchart LR
  A[Perfis da marca<br/>TikTok · Reels · Shorts] --> B[Bio/link<br/>ou comentário fixado]
  P[Streamers parceiros<br/>cortes autorizados] --> A
  B --> L[Landing<br/>clipeiaki.vercel.app]
  L --> M[Isca gratuita<br/>e-mail com consentimento]
  M --> N[Sequência de 5 e-mails]
  N --> L
  L --> C[Planos → Checkout Cakto]
  C --> O[Onboarding:<br/>motor + Claude/Codex + 1º corte]
  O --> R[Retenção: resumo semanal,<br/>Studio, comunidade]
  R --> I[Indicação + depoimento]
  I --> A
```
| Etapa | Pergunta que responde | Evento medido | Existe hoje? |
|---|---|---|---|
| Atenção | o conteúdo prende? | views, retenção 3 s, % assistido, comentários, salvamentos | nas plataformas |
| Visita | o conteúdo leva à landing? | `visit` + UTM | ✅ `landing/api/track.js` |
| Interesse | quer ver o preço? | `plans_view` | ✅ |
| Lead | aceita receber e-mail? | `lead_signup` | ❌ criar (§8) |
| Intenção | clica para pagar? | `checkout_click` → `checkout_opened` | ✅ |
| Compra | pagou? | webhook Cakto aprovado (+ `purchase_return`) | ✅ (G1 pendente) |
| Ativação | teve o 1º corte aprovado? | `first_clip_approved` ≤ 48 h | ❌ criar no app (decisão do dono) |
| Retenção | renovou? | cobrança do 2º mês aprovada | ✅ via webhook |
| Indicação | trouxe alguém? | `ref` na UTM / cupom de indicação | ❌ (§7) |

## 3. Atrair (topo) — público que faz live
**Princípio:** o corte é o anúncio. Cada post mostra o resultado (antes/depois, legenda karaokê, vertical), nunca um slide.
Regras do `/viralizei` valem em tudo: cold open no clímax, gancho ≤ 7 palavras em 0–3 s, legenda só da fala, 1 emoji no máximo,
nada parado > 1 s, −14 LUFS, final que emenda (loop), pergunta de comentário que divide opinião, rotação de ângulos.

### 3.1 Pilares de conteúdo (perfis da marca @ClipeiAKI)
| Pilar | Peso | O que é | Exemplo de gancho (≤ 7 palavras) | Quem produz |
|---|---|---|---|---|
| P1 Antes → depois | 35 % | 3 s da gravação horizontal → o corte vertical pronto | "Quatro horas de live. Um corte." | Motion Director (UI real + material autorizado) |
| P2 Ofício de corte para streamer | 25 % | dicas práticas: gancho, horário, legenda, qual momento cortar | "Seu corte morre nos primeiros 2 segundos" | Marketing Intelligence + `social` |
| P3 Corte da semana (parceiros) | 20 % | o melhor corte de um streamer parceiro, com crédito e link | "O chat não esqueceu isso até hoje" | esteira `/viralizei` (só com autorização) |
| P4 Bastidores Eclyss | 10 % | construindo o ClipeiAKI em público: o que entrou, o que não entrou ("ainda não posta sozinho") | "O que a gente ainda não faz" | Marketing Intelligence |
| P5 Peças de anúncio | 10 % | os filmes A/B/C do Motion Director como orgânico (testa criativo sem gastar) | "Esse momento quase se perdeu" | Motion Director |
**Proibido:** streamers ou gameplay de terceiros sem autorização escrita; "publica sozinho"; "grátis"; promessa de ganho/alcance.

### 3.2 Canais e cadência
| Canal | Papel | Cadência inicial | Observação |
|---|---|---|---|
| TikTok | descoberta principal | 1–2/dia | mesma peça, legenda e título nativos |
| Instagram Reels | descoberta + prova (perfil vira vitrine) | 1/dia | destaques fixos: "Como funciona", "Planos", "Requisitos" |
| YouTube Shorts | descoberta + busca | 1/dia | título com palavra-chave ("cortes de live", "clipador Twitch") |
| Twitch / Discord de comunidades de streamers | relacionamento | semanal | participar como marca útil, sem spam; recrutar parceiros |
| Busca (Google) | Q2 | 2 artigos/mês | "como fazer cortes de live", "como cortar live da Twitch para TikTok" |
| Mídia paga (Meta/TikTok Ads) | **depois** de G1–G4 e de 3 criativos orgânicos vencedores | — | pixel da Meta já existe na landing, com consentimento |
Volume vem de **reaproveitamento**: 1 roteiro → 3 formatos (vídeo 9:16, carrossel de 5 telas, post de texto) → 3 redes.

### 3.3 Programa de streamers parceiros (topo + prova + primeiros clientes)
1. **Quem:** streamers de 50–2.000 espectadores médios (GTA RP, Just Chatting, FPS), que fazem live ≥ 3×/semana e ainda não têm clipador.
2. **Oferta ao parceiro:** a marca publica de 2 a 4 cortes/semana do canal dele, com crédito e link; ele recebe os cortes em MP4 para usar.
   Contrapartida: autorização escrita (termo simples com data e escopo) e, se gostar, depoimento.
3. **Conversão:** depois de 4 semanas, convite para assinar com o próprio canal no Live Monitor (o parceiro já viu o resultado).
4. **Por que funciona:** cada parceiro traz a audiência dele para o perfil da marca, gera prova social real e é um cliente quente.
5. **Limite honesto:** é trabalho manual de relacionamento; começa com 5 parceiros, mede, depois escala.

## 4. Converter (meio) — da atenção ao e-mail e à intenção
### 4.1 Isca gratuita (lead magnet)
- **"Kit do Corte: 30 ganchos e 10 momentos de live que viram corte"** (PDF + planilha de calendário de 30 dias).
  É útil sem o produto, fala com o problema exato e posiciona o ClipeiAKI como o jeito de fazer isso sem editar à mão.
- Captura: 1 campo (e-mail) + caixa de consentimento LGPD separada ("quero receber dicas e ofertas do ClipeiAKI"), descadastro em 1 clique.
- Onde: link da bio, comentário fixado dos vídeos P2, página própria na landing (**proposta**: alteração da landing depende da sua
  aprovação, porque a landing faz parte do SaaS).

### 4.2 Sequência de nutrição (5 e-mails em 10 dias) — envio pelo provedor já usado (Brevo), depois de aprovado
| Dia | Assunto (rascunho) | Objetivo |
|---|---|---|
| 0 | Seu Kit do Corte chegou | entrega + 1 dica imediata (gancho de 7 palavras) |
| 2 | O corte que esfria | o problema: o tempo entre o momento e a publicação; antes/depois real |
| 4 | Do bruto ao corte, em 4 passos | como o ClipeiAKI funciona, com o requisito dito claramente (PC 8 GB + Claude/Codex) |
| 7 | "Posta sozinho?" e outras dúvidas honestas | objeções: sem teste grátis → direito de arrependimento de 7 dias (CDC art. 49, já na política); não publica sozinho ainda; não promete alcance |
| 10 | Escolha seu plano | Creator × Studio lado a lado; 1 CTA para a página de planos |
Saída da sequência ao comprar; quem não comprou recebe 1 conteúdo útil por semana (newsletter "Corte da semana").

### 4.3 Landing — ajustes propostos (não aplicados; precisam da sua aprovação)
1. Vídeo de demonstração real no primeiro quadro (peça do Motion Director) em vez de texto antes da prova.
2. Bloco "Antes de assinar" com os requisitos e o direito de arrependimento de 7 dias, logo acima dos botões de plano.
3. Captura de e-mail da isca para quem ainda não vai comprar (evento `lead_signup`).
4. Depoimentos dos parceiros assim que existirem (com autorização).

## 5. Vender (fundo)
- **Oferta:** assinatura mensal, cancela quando quiser, **7 dias de arrependimento** (fato legal, comunicado sem exagero). Sem escassez falsa
  (o pop-up de 30 min foi removido por sua decisão e não volta).
- **Escolha de plano:** Creator para começar; Studio para quem acompanha várias lives ou quer a identidade do canal. Recomendação no e-mail
  do dia 10 e na landing por perfil ("1 canal → Creator · clipador ou várias lives → Studio").
- **Recuperação de checkout:** quem chegou em `checkout_opened` e não pagou em 24 h recebe 1 e-mail lembrando o requisito e o arrependimento
  de 7 dias — **depende** de saber o e-mail (só se a Cakto expuser o abandono por webhook/integração: [verificar]).
- **Upgrade Creator → Studio:** e-mail e aviso no app quando o assinante bate 80 % da franquia ou usa o Live Monitor em 3 lives.

## 6. Engajar — nos conteúdos e depois da compra
### 6.1 Engajamento nos conteúdos (comunidade em volta do perfil)
- **Pergunta que divide opinião** em todo post (ex.: "Corte com ou sem legenda?", "Qual momento da sua live viraria corte?").
- **Responder comentários na 1ª hora** e transformar o melhor comentário em vídeo-resposta (formato nativo do TikTok/Reels).
- **Séries com número** ("Corte que esfriou #3") para criar hábito e seguir.
- **Comentário fixado** com o link da isca (P2) ou dos planos (P1/P5).
- **Desafio mensal de parceiros:** "melhor corte do mês" votado nos comentários; o vencedor ganha destaque no perfil (sem prêmio em dinheiro).
- **Comunidade (Q2):** servidor no Discord "Clube do Corte" para streamers e clipadores, com canais de feedback de cortes. Começar só quando
  houver ≥ 30 assinantes ou parceiros ativos, para não nascer vazio.

### 6.2 Depois da compra (ativação e retenção)
| Quando | O quê | Meta |
|---|---|---|
| Compra | e-mail de boas-vindas: 3 passos (instalar motor → conectar Claude/Codex → enviar 1 vídeo curto) + vídeo "Como usar" da área de membros | — |
| +24 h sem motor conectado | e-mail de ajuda com o passo exato que falta | motor conectado em 24 h |
| +48 h sem corte aprovado | e-mail "seu primeiro corte em 10 minutos" com um vídeo de teste | **1º corte aprovado ≤ 48 h** |
| Semanal | "Sua semana de cortes": quantos cortes, qual ainda está para revisar | hábito |
| Dia 25 | pedido de depoimento + "como está indo?" (1 pergunta) | prova social e sinal de churn |
| Cancelamento | 1 pergunta de motivo + caminho de volta (sem desconto automático) | aprender |
Esses gatilhos dependem de eventos no app (motor conectado, corte aprovado) — **o app não é alterado sem sua aprovação**.

## 7. Indicação
- **Fase 1 (sem custo):** o parceiro e o assinante satisfeito recebem um link com UTM própria (`utm_source=ref&utm_content=<handle>`) e
  aparecem no "Corte da semana". Medimos quantas compras vêm de cada link.
- **Fase 2 (decisão sua):** recompensa por indicação (ex.: 1 mês de Creator por assinante indicado que passar dos 7 dias) ou programa de
  afiliados da Cakto [verificar condições e custo].

## 8. Métricas e painel
- **Norte:** assinaturas ativas pagas (e MRR).
- **Semanais:** views e % de retenção 3 s por pilar; visitas por UTM; `plans_view/visit`; leads/visita; `checkout_opened/plans_view`;
  compras/checkout; ativação ≤ 48 h; renovação do mês 2; compras por link de indicação.
- **Já existe:** contadores anônimos da landing (`visit`, `plans_view`, `checkout_click`, `checkout_opened`, `purchase_return`) com
  painel por token (`landing/api/metrics.js`) e UTMs capturadas. **Falta:** `lead_signup`, `first_clip_approved` e a ligação UTM → compra.
- **Regra de leitura:** taxas só com janelas fechadas (um checkout de hoje ainda é pendente, não perdido).

## 9. Quem faz o quê (agentes e skills)
| Etapa | Agente / skill |
|---|---|
| Contexto de produto e posicionamento | Marketing Intelligence + `product-marketing` |
| Plano, calendário e prioridades | Marketing Intelligence + `marketing-plan`, `content-strategy`, `marketing:campaign-plan` |
| Roteiros e posts | `social`, `copywriting`, `hook-writer-sms`, `viral-tiktok-hooks`, `/viralizei` |
| Vídeos (anúncios, antes/depois, P5) | **Motion Director** (`.claude/skills/motion-director`) a partir de um BRIEF |
| Isca gratuita | `lead-magnets` |
| E-mails | `emails`, `marketing:email-sequence` |
| Landing (propostas) | `cro`, `copywriting`, `marketing-psychology` |
| Onboarding / ativação | `onboarding` |
| Indicação | `referrals` |
| Medição | `analytics`, `marketing:performance-report` |
| Revisão de marca e de promessas | `marketing:brand-review` contra a Matriz de Promessas |
| Rotinas automáticas | `marketing-loops` (fase 2) |

## 10. Roteiro de 30/60/90 dias
| Janela | Atrair | Converter / vender | Engajar | Depende de |
|---|---|---|---|---|
| Dias 1–14 | calendário de 2 semanas (5 pilares); 10 peças roteirizadas; 1º lote de vídeos do Motion Director | isca "Kit do Corte" escrita; sequência de 5 e-mails escrita | regras de comentário; lista de 20 streamers candidatos | sua aprovação para publicar |
| Dias 15–30 | publicação diária nos 3 perfis; 5 parceiros recrutados | página de captura (proposta à landing); evento `lead_signup` | primeiros vídeos-resposta | aprovação da landing; consentimento LGPD |
| Dias 31–60 | dobrar o pilar que tiver melhor retenção 3 s; corte entra no Google (2 artigos) | abrir checkout no fim da sequência **se G1–G4 fechados** | onboarding por e-mail; resumo semanal | G1–G4; eventos no app |
| Dias 61–90 | 1º teste pago com os 3 criativos vencedores (orçamento a definir) | upgrade Creator → Studio | Clube do Corte (se ≥ 30 ativos); 1º depoimento | orçamento aprovado |

## 11. Automação (fase 2 — depois da sua aprovação deste funil)
| Rotina | Gatilho | Ferramenta | Já existe? | Precisa de você |
|---|---|---|---|---|
| Produção de vídeos (antes/depois, anúncios) | BRIEF semanal | Motion Director (render determinístico + QA) | ✅ | aprovar cada lote |
| Cortes de parceiros + títulos/legendas | live do parceiro terminou | esteira `/viralizei` (`esteira.py`) | ✅ | autorização escrita de cada parceiro |
| Agendamento e postagem nos perfis **da marca** | aprovação do lote | `publish/scheduler.py` (conta própria) | ✅ código; credenciais suas | conectar as contas da marca e liberar postagem |
| Captura de lead + sequência de e-mails | `lead_signup` | Brevo (já é o provedor transacional) | parcial | usar a conta para marketing (custo do plano a confirmar) |
| Onboarding e resumo semanal | eventos do app | Brevo + eventos novos no app | ❌ | aprovar mudança no app |
| Relatório semanal do funil | toda segunda 9h | tarefa agendada do Claude + `landing/api/metrics.js` + `marketing:performance-report` | ❌ | token de métricas e horário |
| Escuta social (quem pede "clipador") | diário | `social` (receitas públicas Reddit/Bluesky) | ❌ | — |
| Recuperação de checkout | `checkout_opened` sem compra em 24 h | Cakto + Brevo | ❌ | verificar se a Cakto entrega o abandono |

## 12. Decisões que dependem de você
1. Aprovar este funil (ou ajustar pilares, canais e cadência).
2. Liberar a publicação nos perfis da marca (quais contas existem hoje: TikTok, Instagram, YouTube?).
3. Aprovar o programa de streamers parceiros e o termo de autorização.
4. Aprovar as mudanças propostas na landing (§4.3) e os eventos novos no app (§2, §6.2).
5. Fechar os portões G1–G4 antes de empurrar para a compra; aprovar os números de franquia (G5).
6. Orçamento: e-mail marketing (Brevo) e, mais tarde, mídia paga.
