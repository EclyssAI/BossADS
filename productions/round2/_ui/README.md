# Capturas reais da UI do ClipeiAKI (round 2)
- Fonte: app `web/` do repositório EclyssAI/ClipeiAKI-Eclyss @ da829f9, executado **localmente** (uvicorn, SQLite isolado fora do repo, `ALLOW_COMP_GRANTS=1` só para desenvolvimento). Nenhum arquivo do SaaS foi alterado.
- Conta de demonstração local; o projeto "Live de sexta — exemplo" e os 3 cortes são **conteúdo ilustrativo** (fotos licenciadas de `../qualification/_assets`, sem streamers). A interface (telas, textos, botões, estados) é a real.
- Viewport 432×768 @2.5x = 1080×1920 (9:16 nativo).
| Arquivo | Tela/estado |
|---|---|
| 01_inicio | Início: "Você tem 2 cortes esperando sua revisão" |
| 02_enviar | Criar cortes: etapas Escolher o vídeo → Encontrar momentos → Revisar cortes → Baixar |
| 03_live | Live Monitor: 10 transmissões, horas, cortes de live |
| 04/05_projeto | Projeto pronto: esteira + cortes "Para revisar" |
| 06_antes_aprovar / 07_aprovado | botão Aprovar corte → Baixar MP4 + aviso "Corte aprovado. Já pode baixar." (06_aprovar_box.json = posição do botão em px CSS) |
| 08_editor | Editar corte: título no vídeo, título da postagem, descrição, hashtags |
| 09_biblioteca / 10_recursos | Biblioteca de aprovados / Recursos (identidade visual) |

## Variantes do filme A (recaptura)
`A_04_projeto`, `A_06_antes_aprovar` e `A_07_aprovado` vêm das mesmas telas reais, recapturadas da mesma forma (app local e banco isolado no scratchpad). A única diferença: o corte 1 de demonstração passou a usar a foto dos fogos (`../_assets/fw_clip_v.jpg`, CC BY 2.0, créditos em `../_assets/CREDITS.md`). Para a recaptura, o status do corte 1 voltou a "ready" **só no banco de teste**. Nada no SaaS foi alterado.
