# Primeira Semana de Volta — entrega e status (7/12/2026, segunda revisão)

Este arquivo é público, porque o repositório é público. Kit pago, handoff completo, dados do vendedor e configuração da Cakto ficam em `_privado/`, que o `.gitignore` exclui do git.

## Onde está cada coisa
| Item | Local | Versionado? |
|---|---|---|
| Landing (fonte) | `site/` (`index.html`, `css/`, `js/`, `img/`, `amostra.pdf`, `legal/*.body.html`) | sim |
| Montagem do site | `tools/build.py` (marcadores de CPF/endereço só são preenchidos a partir de `_privado/vendedor.env`) | sim |
| Deploy de pré-visualização | `tools/deploy_preview.py` | sim |
| Testes | `tests/e2e.js` | sim |
| Capturas | `evidencias/` | sim |
| Kit pago (PDF, DOCX, ZIP) | `_privado/kit/` | **não** |
| Geradores do kit | `_privado/build/` | **não** |
| Configuração Cakto | `_privado/cakto/CAKTO_CONFIG.md` | **não** |
| Handoff da oferta | `_privado/OFFER_HANDOFF.md` | **não** (tem o conteúdo pago completo) |

## Link para aprovação
- **https://primeira-semana-de-volta-j09ghd8wj-awua-d51709b5.vercel.app**: versão atual, deploy de pré-visualização no projeto `primeira-semana-de-volta`, time Awua (Pro Trial).
- `primeira-semana-de-volta-hazel.vercel.app` ainda serve a primeira versão desta sessão. Ela não foi promovida para a nova.
- Todos os deploys do projeto exigem login na Vercel com uma conta do time (`ssoProtection: all`). Sem login, a resposta é 302.
- `noindex`, `robots.txt` bloqueando tudo e compra desligada. CPF e endereço aparecem como “[pendente]”.
- O site antigo, `primeira-semana-de-volta.vercel.app`, fica em outro escopo da Vercel (`eclyssai-glitchs-projects`), que este acesso não alcança. Ele não foi alterado.

## Direção visual (skill `frontend-design`, escolhida com `find-skills`)
- Ideia: uma agenda de papel preenchida com caneta azul, com marca-texto onde falta alguém.
- Cores: papel `#F7F7F3`, caneta `#1D2F6F`, texto secundário `#4A5375`, pauta `#CBD5E8`, marca-texto `#FFE14D`. O verde do kit (`#1C3329`) aparece só no card de compra e nos objetos do kit.
- Tipografia: Bricolage Grotesque (OFL, 75 KB, hospedada no próprio site, licença em `site/fonts/`) nos títulos e horários. Fonte do sistema no texto corrido.
- Movimento: o momento principal é a linha do tempo da segunda, em que o trajeto se desenha e o marca-texto passa sobre os 10 minutos. Também há uma entrada curta das imagens, os recortes que se assentam na abertura e a transição ao trocar de resposta. Nada disso roda com movimento reduzido.
- Saíram creme com terracota, rótulos em caixa alta, “→” nos botões e metas com “·”.
- Peso da primeira carga no celular: cerca de 293 KB.

## Testes (`tests/e2e.js`, Chromium, build local idêntico ao deploy): 56 de 56 passaram
- As 20 combinações (4 prazos × 5 prioridades): cena, duas ações, ficha grátis, ordem do kit e URL sem respostas.
- Rotas contrastantes com captura: T7+QUEM (ficha de 2 dias), TND+pular (lista de pendências), T30+IMPREV (Plano B primeiro), pular+pular (passo neutro).
- Voltar, Editar respostas e troca de resposta, incluindo a restauração da ordem do kit.
- “Ver o kit e o preço” leva ao card de compra sem passar pelas perguntas.
- Preço e CTA coerentes. Sem preço riscado, parcelamento ou cronômetro. Nenhum campo de pagamento na landing.
- Links legais com resposta 200, presentes no rodapé e junto à oferta.
- Nenhum arquivo pago publicado (cada nome testado devolve 404) e nenhuma requisição a terceiros.
- 360, 390 e 1280 px: sem rolagem horizontal. Primeira dobra com título, subtítulo, dois botões, apoio e kit. Alvos de toque com pelo menos 40 px.
- Teclado: link de pular, perguntas por Enter com foco certo, diálogo de ampliar com foco e Esc.
- Movimento reduzido: sem animação de entrada. Sem JavaScript: conteúdo e oferta visíveis.
- Contraste WCAG AA nos textos e ausência de erros de console.
- Critério de 5 segundos da primeira dobra: revisão minha pelas capturas, **não** um teste com usuárias.

## Kit gerado nesta sessão
O kit produzido antes não estava acessível neste ambiente. Ele foi gerado de novo a partir do handoff, com o mesmo conteúdo, IDs e exemplo fictício:
`00-comece-aqui.pdf`, `01..04-ficha-*-celular.pdf` (preenchíveis), `kit-completo-celular.pdf` (128 campos), `kit-A4-imprimir.pdf`, `kit-editavel.docx`, `exemplo-ficticio-preenchido.pdf`, `kit-completo.zip`.

## Cakto
Nesta sessão não havia conector oficial da Cakto. Nada foi criado, alterado ou cobrado. O passo a passo para o painel (produto, oferta única, Members V3 com “Comece aqui” e as quatro fichas, formatos, e-mail e testes) está em `_privado/cakto/CAKTO_CONFIG.md`.

## Onde o CPF e o endereço vão aparecer (depois que você confirmar por meio privado)
1. No card de compra, item “Vendedor”: nome, “pessoa física”, CPF e endereço.
2. No topo e na seção 1 dos Termos, e na identificação da Licença, da Privacidade e de Suporte e Reembolso.
3. O rodapé mostra só o nome.

O build público (`tools/build.py <saída> --publico`) recusa montar sem esses dados.

## Vercel
- Time Awua: plano Pro em teste (`trialing`), de 02/12/2026 até **16/12/2026, 11:50 UTC**. Sem forma de pagamento cadastrada e sem cancelamento agendado.
- Nada foi contratado, ativado ou renovado.
