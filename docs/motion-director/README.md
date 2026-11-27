# ECLYSS — Motion Director

Agente permanente de direção audiovisual, motion design 2D/3D, edição e produção publicitária. Recebe briefings do Marketing Intelligence e os transforma em vídeos com pipeline determinístico, assets reais licenciados e QA objetivo.

## O que foi entregue
| Item | Onde |
|---|---|
| Skill nativa do Claude Code (carregada automaticamente) | `.claude/skills/motion-director/SKILL.md` + `references/` (10 guias, carregados sob demanda) |
| Motor de animação determinístico (curvas por papel, springs, câmera 2D, beat map, tipografia cinética) | `.claude/skills/motion-director/engine/mdk.js` |
| Renderizador (Playwright → FFmpeg, motion blur por subframes, paralelo, WebGL) | `tools/render.mjs` |
| Trilha + SFX sintetizados + mix (−14 LUFS, true-peak seguro p/ AAC) a partir da timeline | `tools/audio_engine.py` |
| QA objetivo (formato, integridade, loudness, sync, movimento mecânico, final) | `tools/qa.py` |
| Decomposição de referências (cortes, energia, forma das curvas, câmera, paleta, tempo) | `tools/analyze_video.py` |
| Assets reais licenciados + colagem (recorte, papel rasgado, duotone, grade, retícula, corner-pin) | `tools/assets/*.py`, `library/scenes/collage.js` |
| Biblioteca: curvas/springs, rigs de câmera, cenas reutilizáveis, 13 SFX | `library/` |
| 7 subagentes (direção criativa, retenção, motion, 3D, edição/assets, som, QA independente) | `.claude/agents/md-*.md` |
| Timeline central (fonte única para imagem, som e QA) | `productions/**/timeline.json` (modelo em `templates/production/`) |
| Referências medidas (só números/gráficos) | `docs/motion-director/references/` + `references/09-studio-decompositions.md` |
| 3 testes de qualificação (projetos editáveis + renders + evidências de QA) | `productions/qualification/0{1,2,3}-*/` |
| Relatório de qualificação | `docs/motion-director/QUALIFICATION_REPORT.md` |
| Auditoria de ferramentas/licenças/segurança | `.claude/skills/motion-director/references/10-toolchain.md`, `docs/motion-director/LICENSE_AUDIT.md` |

## Como usar (resumo)
```bash
# uma vez
npm ci --prefix .claude/skills/motion-director/vendor
python3 -m venv ~/.mdvenv && ~/.mdvenv/bin/pip install librosa scenedetect opencv-python-headless soundfile scipy pillow "rembg[cpu]"
# produção
MD_PYTHON=~/.mdvenv/bin/python .claude/skills/motion-director/tools/produce.sh productions/qualification 01-product-reveal
```
No Claude Code: peça o vídeo normalmente (a skill `motion-director` é acionada) ou cite um agente, ex.: "use o md-creative-director neste briefing".

## Objetivo permanente (registrado no lugar de `/goal`, que não está disponível nesta sessão)
> Qualificar o Motion Director para produção audiovisual profissional: cada filme deve passar em todos os gates objetivos e atingir ≥ 75/100 na revisão independente contra as referências de estúdio, com assets reais licenciados, claims verificados e sem prometer viralização. Loop: pesquisa → decomposição → implementação → render → auditoria → correção.
