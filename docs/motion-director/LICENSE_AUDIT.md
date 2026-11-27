# Auditoria de licenças, dependências e segurança

## Ferramentas (instaladas ou testadas)
| Componente | Versão | Licença | Uso comercial | Status no projeto |
|---|---|---|---|---|
| Chromium + Playwright | pré-instalados no ambiente | BSD / Apache-2.0 | sim | renderizador principal |
| FFmpeg | 6.1.1 (Ubuntu) | LGPL/GPL (build da distro) | sim (uso como ferramenta) | encode/mux/medições |
| three.js | 0.187.0 (fixado em `vendor/package.json`, `npm audit`: 0 vulnerabilidades) | MIT | sim | 3D principal |
| librosa / PySceneDetect / OpenCV / numpy / scipy / soundfile / Pillow | 1.0.1 / 0.7.3 / 5.1 / … | ISC / BSD-3 / Apache-2.0 / BSD / BSD / BSD / HPND | sim | áudio + QA |
| rembg + onnxruntime (+ pesos IS-Net/U2Net) | 2.0.88 / 1.32 | MIT / MIT (pesos: Apache-2.0/MIT dos autores) | sim | recortes |
| HyperFrames | 0.9.102 (testado em sandbox) | Apache-2.0; usa GSAP (licença "Standard no charge") | sim; telemetria PostHog — desligar com `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`; busca GSAP em CDN e fontes Google na verificação | secundário (edição em Studio) |
| Remotion | 4.0.547 (testado em sandbox) | Remotion License | **empresas com > 3 pessoas precisam de Company License paga** | só com licença |
| Motion Canvas | 3.17.2 | MIT | sim | rejeitado (instalação travou em conflito de peer `vite`; sem render headless oficial) |
| Blender | 4.5.3 LTS (sha256 conferido, fora do repo) | GPL-3 (arquivos produzidos são do autor) | sim | sob demanda (Cycles CPU ~18 s/quadro; EEVEE indisponível sem GPU) |
| GSAP | 3.15.1 | "Standard No Charge" (gratuito, inclusive comercial; proíbe uso em ferramenta concorrente do Webflow) | sim para anúncios | opcional |
| ArtCraft / PhotoCraft | 0.23.1 (baixado, não executado) | MIT ou Apache-2.0 | sim | preferido para edição em camadas quando liberado (execução bloqueada pelo sistema de permissões: arquivo de checksum da release não encontrado) |

Nenhum serviço pago foi contratado; nenhuma chave de API foi usada; nada foi publicado; o SaaS ClipeiAKI foi apenas lido (clone raso, sem alterações).

## Assets dos filmes de qualificação
- Marca ClipeiAKI: paleta, logo e fontes (Archivo Black e Inter, SIL OFL 1.1 — textos de licença em `productions/qualification/_brand/fonts/`) copiados da landing pública do produto.
- Fotos reais: Wikimedia Commons, somente CC0 / Domínio público / CC BY 2.0–4.0, com autor, licença, URL e alterações em `productions/qualification/_assets/CREDITS.md` (gerado por `prepare.py`). CC BY exige o crédito na legenda/descrição do post.
- Cuidados aplicados: sem pessoas identificáveis, sem logos de terceiros (controle sem marca; evitados Xbox/PlayStation/Apple/Logitech), sem nome comercial real (fachada recortada acima do letreiro), sem textos do evento documentado na foto dos rastros de luz (recorte abaixo do viaduto). Observação: as fotos de rastros de luz vêm de um registro do evento "Act On Climate" (Seattle, 2015); o recorte não mostra nada do evento, mas convém saber a origem antes de usar em anúncio pago.
- Trilhas e SFX: 100 % sintetizados pelo `audio_engine.py` (sem samples de terceiros).
- Referências de estúdio: os vídeos foram baixados só para medição (fora do repositório); no repo ficam apenas números e gráficos de energia, sem quadros dos filmes.

## Riscos para os anúncios definitivos
1. Rosto de streamer / gameplay de terceiros (ex.: GTA) só com liberação por escrito — a política do próprio produto já evita mostrar streamers.
2. Trilha sintetizada é simples; para anúncio principal, licenciar trilha (cliente/compositor) mantendo a mesma timeline.
3. Claims: usar só os verificados em `_brand/brand.json` (`verified_claims`); nunca "publicação automática", templates premium, biblioteca de assets ou promessas de alcance.
