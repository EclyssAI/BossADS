# Relatório de qualificação — ECLYSS Motion Director

Data: 2026-11-27 · Produto piloto: **ClipeiAKI** (lives e gravações → cortes verticais com legenda) · Formato: 9:16, 1080×1920, 30 fps.
Status: **aguardando sua aprovação**. Nenhum anúncio definitivo foi produzido, nada foi publicado, o SaaS não foi alterado.

## 1. Como o agente foi qualificado
Loop executado: pesquisa → decomposição de referência → implementação → render → auditoria → correção.

1. **Pesquisa**: 7 repositórios indicados (claude-motion-design, motion-director, claude-motion, HyperFrames, video-creator-skills, extreme-motion-design, ae-motion) lidos como fonte de ideias (não executados); páginas e vídeos das referências obrigatórias; School of Motion; ArtCraft (sua indicação).
2. **Decomposição medida** das referências (`tools/analyze_video.py`): cortes, duração de planos, energia de movimento, forma das curvas (ease-out/in/in-out/linear), câmera, paleta, tempo musical, loudness → `references/09-studio-decompositions.md`.
3. **Testes comparativos de stack** com a mesma cena → stack principal própria (seek(t) + Playwright + FFmpeg + Three.js), HyperFrames como secundária, Remotion só com licença, Motion Canvas rejeitado, Blender sob demanda (`references/10-toolchain.md`).
4. **Correção de rumo pela sua revisão**: a 1ª versão usava cenas vetoriais próprias e ficou genérica. Refiz os três filmes com **assets reais** (fotos licenciadas do Wikimedia Commons, recortes, papel rasgado, colagem, grade na paleta da marca).
5. **QA objetivo** (gates G1–G7) + **revisão independente** por subagente que não produziu os filmes.

## 2. Resultados
{{RESULTS}}

## 3. Comparação com as referências (o que ainda separa do nível estúdio)
{{GAPS}}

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
