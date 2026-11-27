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
