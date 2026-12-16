# Handoff — 2026-12-16 — Projeto "Fim do Emprego" (guia, portal, 4 shorts r7ex)

## Projeto e escopo
Projeto `~/projetos/fim-emprego` (repo público inematds/fim-emprego). O Nei pediu, em 16/12: "faca um proejto fim do emrpesogo, o forum mundial esta errado ... quamj tem chance neste novio mundo pois IA ... faca vidoes shorts coloca em todos canasis e publique o projeto no protal e no inema.tds". O material de partida foram dois PDFs INEMA Tech (`fontes/`) e o Future of Jobs Report 2027 do Fórum Econômico Mundial. Os shorts ficam no repo `~/projetos/r7ex`.

## Objetivo atual
Os 4 shorts r7ex na fila do lives11 e agendados no Instagram e TikTok do inema.tds (Metricool). Critérios completos em `longrun/2026-12-16-fim-emprego-forum/goal.md`. Pronto quando `producao.py --status` mostrar os 4 em `na_fila` e o vigia continua `fim-emprego-metricool` terminar FEITO.

## Estado aceito
- [confirmed] Kit (análise, simulador, PCV, prompt, pesquisa) — `ANALISE.md`, `simular.py`, `PCV.md`, `PROMPT.md`, `pesquisa/vozes-da-ia.md` — evidência: commit fcbec95; teste: `python3 -m pytest -q testes` → 8 passed
- [confirmed] Guia PT/EN/ES no ar em https://inematds.github.io/fim-emprego/guia/ — `guia/` — evidência: commit ae991d4; `curl` → 200 nas 3 URLs; `pronto-para-revisar.py` → PRONTO
- [confirmed] Revisor independente: PT aprovado com nota 8 (2 defeitos corrigidos), EN e ES com nota 9 — evidência: `~/projetos/wifi/scripts/revisor-nota.py` (item fim-emprego, rodadas 1 a 3)
- [confirmed] Portal: projeto publicado pelo vigia continua — evidência: commit f5d2446 no `~/projetos/portal` ("portal: adiciona fim-emprego")
- [confirmed] Shorts forum-passado e sentido-vida em `na_fila` (lives11) — evidência: `python3 ~/projetos/r7ex/producao/producao.py --status`
- [confirmed] Falha do print com âncora registrada — evidência: commit fc87064 em `~/projetos/r7ex/FALHAS.md`

## Proposto / tentado, não confirmado
- [confirmed] Short `2026-12-16-fim-emprego-vaga-nunca-abre` em `parado`: 61 s, passa de 1 min. Encurtar a fala em ~40 caracteres e retomar.
- [confirmed] Short `2026-12-16-fim-emprego-aprender-ia` em `parado`: o revisor reprovou porque o contador da parte 2 mostra "38" sem o "%". Ajustar o `contador` (campo `em`/`unid`) e retomar.
- [unverified] Agendamento no Metricool (inema.tds) pelo vigia continua `fim-emprego-metricool` (msg 4056 no v3). Ele só libera com os 4 em `na_fila`.
- [unverified] Vídeos explicativo e promocional do guia: vigia continua `guia-fim-emprego` (msg 4054).

## Decisões
- Canal YouTube padrão = lives11 (INEMA Futuros) + Instagram e TikTok do inema.tds — padrão assumido; o Nei ainda não respondeu o que é "todos os canais".
- Prints do r7ex sem âncora: a parte 6 usa `guia/` e a parte 7 usa `https://inema.club` — print com `#` sai em branco.
- Os números saem do PDF oficial, que vence a imprensa: 1.568 empresas e IA "net close to zero" (19 mi criados × 18 mi eliminados).
- 4 shorts, um tema cada: forum-passado, vaga-nunca-abre, aprender-ia, sentido-vida.

## Não fazer (restrições e travas)
- "O Fórum está errado" é tese do Nei: só em 1ª pessoa; simulações sempre rotuladas como simulação — fonte: `~/projetos/output/fim-emprego-guia/FOCO.md`
- Citação de pessoa real só com URL conferida (LIDO) — fonte: `pesquisa/vozes-da-ia.md`
- Shorts só pela fila; nunca upload direto no YouTube — fonte: `~/projetos/r7ex/skill/SKILL.md`
- Metricool só na marca inema.tds (blogId 7797870) — fonte: `~/projetos/output/fim-emprego-metricool/CONTINUAR.md`
- Nunca mexer no Vercel; publicar = push; autor dos commits inematds — fonte: `~/.claude/CLAUDE.md`
- Imagens só pelo Codex image_gen; avatar só pelo estúdio HeyGen — fonte: `~/.claude/CLAUDE.md`

## Arquivos alterados
- `ANALISE.md`, `PCV.md`, `PROMPT.md`, `README.md`, `README.en.md`, `README.es.md`, `simular.py`, `testes/test_simular.py`, `pesquisa/vozes-da-ia.md`, `ferramentas/gerar-foto.sh`, `guia/` (index, en, es, assets), `.github/workflows/pages.yml`, `longrun/2026-12-16-fim-emprego-forum/` — `canal.md` tem um acréscimo das 09:40 ainda sem commit
- Fora do projeto: `~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-*/ficha.yaml` (4 fichas), `~/projetos/r7ex/FALHAS.md`, `~/projetos/output/fim-emprego-guia/` (corpo.*.html, FOCO.md), `~/projetos/output/fim-emprego-portal/CONTINUAR.md`, `~/projetos/output/fim-emprego-metricool/CONTINUAR.md`

## Memória e regras duráveis tocadas
- `~/projetos/r7ex/FALHAS.md` — print com âncora sai vazio
- `~/projetos/wifi/revisor-falhas.md` / `revisor-nota.py` — notas do guia fim-emprego

## Verificação
- Rodado: `python3 -m pytest -q testes` → 8 passed
- Rodado: `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/fim-emprego` → PRONTO
- Rodado: `curl` nas 3 URLs do guia → 200
- Rodado: `python3 r7ex.py checar` nos 4 → ficha OK; `r7ex.py plano` → aprovado nos 4
- Não rodado: conferência no Metricool — ainda não agendado

## Estado em execução
- Processos em segundo plano: nenhum desta sessão. Timers do sistema: `r7ex-producao` (5 min) e `continua.timer` (itens `fim-emprego-metricool` e `guia-fim-emprego`; ver `python3 ~/projetos/wifi/continua/continua.py --status`)
- Servidores / portas: nenhum
- Worktrees / branches abertos: nenhum

## Perguntas abertas e adiados
- Aberta: "todos os canais" é lives11 + inema.tds, ou o mesmo short em mais canais do YouTube? — sem resposta, vale lives11 + inema.tds
- Aberta: das três visões, falta o Playbook (`PLAYBOOK.md`); o Nei quer? — sem resposta, fica sem
- Adiado: sugestões dos revisores EN/ES (sigla LCP×PCV, "(in Portuguese)" nos links do rodapé) — não travam

## Pela metade
- Shorts vaga-nunca-abre e aprender-ia — parou em: `parado` (motivos acima) — falta: editar a ficha e `python3 producao/producao.py --retomar edicoes/<pasta>` (em `~/projetos/r7ex`)

## Próxima ação exata
Em `~/projetos/r7ex`: (A) encurtar a fala de `edicoes/2026-12-16-fim-emprego-vaga-nunca-abre/ficha.yaml` para menos de 60 s (~40 caracteres a menos); (B) na parte 2 de `edicoes/2026-12-16-fim-emprego-aprender-ia/ficha.yaml`, fazer o contador mostrar "38%" (`em: "38%"` e `unid` coerente). Depois, `r7ex.py checar` e `producao.py --retomar` nos dois. Não precisa de aprovação (estúdio HeyGen é free); como a fala do short 2 muda, o avatar dele é refeito.

## Mapa de retomada
- `longrun/2026-12-16-fim-emprego-forum/goal.md` — critérios de pronto
- `longrun/2026-12-16-fim-emprego-forum/canal.md` — fatos, armadilhas e onde está cada coisa
- `~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-aprender-ia/ficha.yaml` — conserto do 38%
- `~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-vaga-nunca-abre/ficha.yaml` — encurtar
- `~/projetos/output/fim-emprego-metricool/CONTINUAR.md` — o que a fase 2 do Metricool faz

## Perguntas-teste
1. Qual é a tarefa atual e o critério de pronto? → os 4 shorts em na_fila e agendados no inema.tds — fonte: `longrun/2026-12-16-fim-emprego-forum/goal.md` — chave: `na_fila`
2. Qual foi a última decisão e por quê? → prints sem âncora (guia/ e inema.club), porque o print com # sai vazio — fonte: commit fc87064 (`~/projetos/r7ex/FALHAS.md`) — chave: `âncora`
3. O que não pode mudar? → só a fila do lives11, nunca upload direto; Metricool só na marca inema.tds — fonte: `~/projetos/output/fim-emprego-metricool/CONTINUAR.md` — chave: `7797870`
4. O que está pela metade? → shorts vaga-nunca-abre (61 s) e aprender-ia (38 sem %) parados — fonte: `~/projetos/r7ex/producao/estado.json` — chave: `aprender-ia`
5. Qual é a próxima ação, por quê, e precisa de aprovação? → corrigir as 2 fichas e `--retomar`, para liberar o Metricool; não precisa de aprovação — fonte: `~/projetos/r7ex/producao/estado.json` — chave: `--retomar`

## Checagem de compartilhamento
- Sem segredos, tokens, cookies, dados pessoais ou endpoints privados: sim (blogId do Metricool é ID de marca, não credencial)


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: c6d3faf5c76499d854e2f758405de8623f8734fd · branch: main
- arquivos sujos fora de handoffs/: 1
- `longrun/2026-12-16-fim-emprego-forum/canal.md` · sha256:3018ca5173a2 · sujo
- `longrun/2026-12-16-fim-emprego-forum/goal.md` · sha256:ec7bd9f382ad · citado
- `ANALISE.md` · sha256:4bf557f371b7 · citado
- `simular.py` · sha256:880f34f3e973 · citado
- `PCV.md` · sha256:e6e9809b445d · citado
- `PROMPT.md` · sha256:56b07ef6fc2e · citado
- `pesquisa/vozes-da-ia.md` · sha256:77f4ba2d77a9 · citado
- `README.md` · sha256:0f629a498fa4 · citado
- `README.en.md` · sha256:2d323229fe4a · citado
- `README.es.md` · sha256:c99820e5a31a · citado
- `testes/test_simular.py` · sha256:b5525c0bba0c · citado
- `ferramentas/gerar-foto.sh` · sha256:1a4a2cf7e698 · citado
- `.github/workflows/pages.yml` · sha256:2cc6468e0a8a · citado

### Repo do trabalho: /home/nmaldaner/projetos/r7ex
- commit: fc8706499788e3e80ec162a58348ef100cd680d3 · branch: main
- arquivos sujos: 2076 (lista cortada)
- impressão de todos os sujos: fdd8bb4a4f8ea605
- `.descartes/plano-90-dias-p2-relogio.png` · sha256:e23fceaadaf4 · sujo
- `.layout-meia-ok` · sha256:e3b0c44298fc · sujo
- `README.md` · sha256:7d98801ab495 · sujo
- `_descartados/kling-agnes-avatar-com-marca/avatar-heygen.mp4` · sha256:3ce17fe095e8 · sujo
- `_descartados/kling-agnes-avatar-com-marca/avatar-heygen.wav` · sha256:3c38416355b0 · sujo
- `_descartados/kling-agnes-avatar-com-marca/avatar.mp4` · sha256:2b292c55d45c · sujo
- `_descartados/kling-agnes-avatar-com-marca/avatar.wav` · sha256:c4c37656afed · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/folha.jpg` · sha256:08a92788da9c · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/mapa-avatar.mp4` · sha256:0f1bf1dd41fe · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q00.jpg` · sha256:038a8d0fc584 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q01.jpg` · sha256:6a56bbe41232 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q02.jpg` · sha256:3dd5440540ff · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q03.jpg` · sha256:97a932d44e55 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q04.jpg` · sha256:7a2c1da0e5d4 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q05.jpg` · sha256:7fa395763ac2 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q06.jpg` · sha256:a568dc1e61e3 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q07.jpg` · sha256:3d038c6b970f · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q08.jpg` · sha256:1bd2f338a655 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q09.jpg` · sha256:cf47bb8da577 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q10.jpg` · sha256:4cf169714fc0 · sujo
- `_descartados/kling-agnes-avatar-com-marca/build/q11.jpg` · sha256:33cac533c828 · sujo
- `_descartados/kling-agnes-avatar-com-marca/fala.txt` · sha256:be5dd3bb906a · sujo
- `_descartados/kling-agnes-avatar-com-marca/meia.txt` · sha256:e3b0c44298fc · sujo
- `_descartados/kling-agnes-avatar-com-marca/ritmo.json` · sha256:4619711acb8a · sujo
- `_descartados/kling-agnes-avatar-com-marca/studio.log` · sha256:6c1344a8739b · sujo
- `_descartados/kling-agnes-avatar-com-marca/tempos-heygen.json` · sha256:bf1055325877 · sujo
- `_descartados/kling-agnes-avatar-com-marca/tempos.json` · sha256:fe7dc5bb73c9 · sujo
- `_descartados/kling-agnes-avatar-com-marca/video.mp4` · sha256:aeb8d23653e8 · sujo
- `_descartados/kling-agnes-avatar-com-marca/video_id.txt` · sha256:fcbb41721009 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives10-ficha-reprovada/capa/p4.png` · sha256:915e9d5ee215 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives10-ficha-reprovada/capa/p6.png` · sha256:1bf4768308bc · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives10-ficha-reprovada/ficha.yaml` · sha256:5f4f319218e9 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives10-ficha-reprovada/plano-critica.json` · sha256:e0d6ccd0cacc · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives23-ficha-reprovada/capa/p3.png` · sha256:ce632bb7d896 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives23-ficha-reprovada/capa/p4.png` · sha256:c89b15b9623c · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives23-ficha-reprovada/ficha.yaml` · sha256:351897cb33cd · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives23-ficha-reprovada/plano-critica.json` · sha256:0654c3150ff3 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives4-ficha-reprovada/capa/p3.png` · sha256:d98da28f4e9b · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives4-ficha-reprovada/capa/p4.png` · sha256:915e9d5ee215 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives4-ficha-reprovada/capa/p6.png` · sha256:1414e3fc1d4e · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives4-ficha-reprovada/ficha.yaml` · sha256:b589bc96f140 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1118-lives4-ficha-reprovada/plano-critica.json` · sha256:feb008812637 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives11b-ficha-reprovada-1522/capa/p3.png` · sha256:baf479002b27 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives11b-ficha-reprovada-1522/capa/p6.png` · sha256:c89b15b9623c · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives11b-ficha-reprovada-1522/chamada-candidatas.md` · sha256:34a1e55ef051 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives11b-ficha-reprovada-1522/ficha.yaml` · sha256:a0bf23282b8e · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives11b-ficha-reprovada-1522/plano-critica.json` · sha256:c5a2e42c5f03 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives23-ficha-reprovada/capa/p3.png` · sha256:baf479002b27 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives23-ficha-reprovada/capa/p6.png` · sha256:f87af93631b4 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives23-ficha-reprovada/chamada-candidatas.md` · sha256:50889f43c069 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives23-ficha-reprovada/ficha.yaml` · sha256:9e5af8311f47 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives23-ficha-reprovada/plano-critica.json` · sha256:77f1b7fd78df · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives9-ficha-reprovada/capa/p4.png` · sha256:68aed05f825c · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives9-ficha-reprovada/capa/p6.png` · sha256:baf479002b27 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives9-ficha-reprovada/chamada-candidatas.md` · sha256:2d6cb6b5466d · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives9-ficha-reprovada/ficha.yaml` · sha256:db6f9060c33b · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1119-lives9-ficha-reprovada/plano-critica.json` · sha256:f609ed582cec · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/.trava-gratis` · sha256:4a3450b9f15d · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/capa/p5.png` · sha256:053e74721152 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/capa/p6.png` · sha256:7d123c945a15 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/chamada-candidatas.md` · sha256:7e6b456c4429 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/ficha.yaml` · sha256:9dc7ebcef287 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/plano-critica.json` · sha256:4b46a72cabd7 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/plano-criticas.jsonl` · sha256:594643c9c156 · sujo
- `edicoes/.descartes/2026-11-18-imersao-d1120-lives23b-ficha-reprovada-1522/plano-rodadas/ficha-1.yaml` · sha256:a5f591c6b3f5 · sujo
- `edicoes/2026-10-18-claude-15-comandos/capa/pedido.txt` · sha256:6de4037d1b0b · sujo
- `edicoes/2026-10-18-claude-15-comandos/capa/prompts-imagegen.txt` · sha256:d780f1ef782d · sujo
- `edicoes/2026-10-18-claude-15-comandos/falas.json` · sha256:9619927b2de5 · sujo
- `edicoes/2026-10-18-claude-15-comandos/ficha.yaml` · sha256:5a8af88c495d · sujo
- `edicoes/2026-10-18-deepseek-flash/capa/pedido.txt` · sha256:5fe24d4b58de · sujo
- `edicoes/2026-10-18-deepseek-flash/falas.json` · sha256:ad0049a39dee · sujo
- `edicoes/2026-10-18-deepseek-flash/ficha.yaml` · sha256:dfe0f0c58f00 · sujo
- `edicoes/2026-10-18-ferramentas-v2/capa/prompts-imagegen.txt` · sha256:906f10b2f244 · sujo
- `edicoes/2026-10-19-atende-academia-promo/capa/pedido.txt` · sha256:b054a014ed9e · sujo
- `edicoes/2026-10-19-atende-academia-promo/falas.json` · sha256:ffab4497006f · sujo
- `edicoes/2026-10-19-atende-academia-promo/ficha.yaml` · sha256:ba589c69814a · sujo
- `edicoes/2026-10-19-atende-fisioterapia-promo/capa/pedido.txt` · sha256:6325277d30f7 · sujo
- `edicoes/2026-10-19-atende-fisioterapia-promo/capa/prompts-imagegen.txt` · sha256:21fe7fbfbd0f · sujo
- `edicoes/2026-10-19-atende-fisioterapia-promo/falas.json` · sha256:6f6683e11f56 · sujo
- `edicoes/2026-10-19-atende-fisioterapia-promo/ficha.yaml` · sha256:007e891e645e · sujo
- `edicoes/2026-10-19-atende-nutricao-promo/capa/anteriores-20261020/p2.png` · sha256:e3e6a2a4af23 · sujo
- `edicoes/2026-10-19-atende-nutricao-promo/capa/anteriores-20261020/p3.png` · sha256:e8c01900d7c9 · sujo
- `edicoes/2026-10-19-atende-nutricao-promo/capa/pedido.txt` · sha256:5a84eb337449 · sujo
- `edicoes/2026-10-19-atende-nutricao-promo/capa/prompts-imagegen.txt` · sha256:57ba30921852 · sujo
- `edicoes/2026-10-19-atende-nutricao-promo/falas.json` · sha256:067636f0cc5a · sujo
- `edicoes/2026-10-19-atende-nutricao-promo/ficha.yaml` · sha256:b8fcb83b78bc · sujo
- `edicoes/2026-10-19-atende-nutricao-promo/video.mp4.envio-v3.acento-errado.json` · sha256:002fe0535906 · sujo
- `edicoes/2026-10-19-bigtech-ipo/FRENTE` · sha256:40d35d30de83 · sujo
- `edicoes/2026-10-19-bigtech-ipo/capa/_antigo/abertura-desce.png` · sha256:3e1bcb57004e · sujo
- `edicoes/2026-10-19-bigtech-ipo/capa/_antigo/abertura-fundo.png` · sha256:47dd4d6c6da3 · sujo
- `edicoes/2026-10-19-bigtech-ipo/capa/_antigo/abertura.png` · sha256:57a6e6978f65 · sujo
- `edicoes/2026-10-19-bigtech-ipo/capa/flux.log` · sha256:37704bc75908 · sujo
- `edicoes/2026-10-19-bigtech-ipo/capa/pedido.txt` · sha256:9b323c972518 · sujo
- `edicoes/2026-10-19-bigtech-ipo/capa/prompts-flux.json` · sha256:19ab61d40e88 · sujo
- `edicoes/2026-10-19-bigtech-ipo/falas.json` · sha256:1107136c0aaf · sujo
- `edicoes/2026-10-19-bigtech-te-paga/FRENTE` · sha256:40d35d30de83 · sujo
- `edicoes/2026-10-19-bigtech-te-paga/capa/flux.log` · sha256:37704bc75908 · sujo
- `edicoes/2026-10-19-bigtech-te-paga/capa/pedido.txt` · sha256:2cd52c6b4d79 · sujo
- `edicoes/2026-10-19-bigtech-te-paga/capa/prompts-flux.json` · sha256:6d0ed11027ba · sujo
- `edicoes/2026-10-19-bigtech-te-paga/capa/velhas/p3-celular.png` · sha256:637bc471f8e0 · sujo
- `edicoes/2026-10-19-bigtech-te-paga/falas.json` · sha256:cdac916867af · sujo
- `edicoes/2026-10-19-bigtech-te-paga/ficha.yaml` · sha256:c13f41ceb98f · sujo
- `edicoes/2026-10-19-bigtech-troco/FRENTE` · sha256:40d35d30de83 · sujo
- `edicoes/2026-10-19-bigtech-troco/capa/_antigo/abertura-desce.png` · sha256:7e7115447e6d · sujo
- `edicoes/2026-10-19-bigtech-troco/capa/_antigo/abertura-fundo.png` · sha256:beac2fe258b2 · sujo
- `edicoes/2026-10-19-bigtech-troco/capa/_antigo/abertura.png` · sha256:1a115c95fb2f · sujo
- `edicoes/2026-10-19-bigtech-troco/capa/flux.log` · sha256:6d4d72e735df · sujo
- `edicoes/2026-10-19-bigtech-troco/capa/pedido.txt` · sha256:356a33f9cef5 · sujo
- `edicoes/2026-10-19-bigtech-troco/capa/prompts-flux.json` · sha256:37e79706a117 · sujo
- `edicoes/2026-10-19-bigtech-troco/falas.json` · sha256:5c78980a9ede · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/ESTADO.md` · sha256:012248cdbf03 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/capa/codex-atual.log` · sha256:99e3cac75d2a · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/capa/codex-retry.log` · sha256:e8e507a70638 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/capa/pedido.txt` · sha256:7b1d6f92aef7 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/capa/prompts-imagegen.txt` · sha256:972aa72b53d2 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/descricao.txt` · sha256:a92471050c46 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/falas.json` · sha256:b4f3469021f5 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/ficha.yaml` · sha256:784af525f353 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/montar-quando-pronto.sh` · sha256:26ea6d0cd245 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/publicacao/.lock` · sha256:e3b0c44298fc · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/publicacao/APROVADO_API_YOUTUBE` · sha256:a2fbfb82c5ba · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/publicacao/dry-run.log` · sha256:976c23bf41eb · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/publicacao/envio-inemaytbot.json` · sha256:3651ec253862 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/publicacao/fila.json` · sha256:5d6f49e7542e · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/publicacao/fila.log` · sha256:1a1b69758508 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/publicacao/fila.py` · sha256:a904404b2f66 · sujo
- `edicoes/2026-10-19-curso-chat-agente-v72/verificacao.json` · sha256:31f7c8fd2a39 · sujo
- `edicoes/2026-10-19-dev-2027/capa/pedido.txt` · sha256:882004011140 · sujo
- `edicoes/2026-10-19-dev-2027/falas.json` · sha256:0a852d135e1d · sujo
- `edicoes/2026-10-19-dev-2027/ficha.yaml` · sha256:fd811c897402 · sujo
- `edicoes/2026-10-19-dev-futuro/capa/pedido.txt` · sha256:21d95d1aec03 · sujo
- `edicoes/2026-10-19-dev-futuro/falas.json` · sha256:e4969c1274fe · sujo
- `edicoes/2026-10-19-dev-futuro/ficha.yaml` · sha256:4d77916e37e3 · sujo
- `edicoes/2026-10-19-dev-prepare/capa/pedido.txt` · sha256:df2e8ac1f1ce · sujo
- `edicoes/2026-10-19-dev-prepare/falas.json` · sha256:a13aba550c56 · sujo
- `edicoes/2026-10-19-dev-prepare/ficha.yaml` · sha256:19a364f21b6f · sujo
- `edicoes/2026-10-19-dev-telegram/POSTADO` · sha256:0499a583d571 · sujo
- `edicoes/2026-10-19-dev-telegram/folha-imagens.jpg` · sha256:968b6cc231f7 · sujo
- `edicoes/2026-10-19-dev-telegram/folha-refeitas.jpg` · sha256:68a7119c3802 · sujo
- `edicoes/2026-10-19-dev-telegram/gerar_dev_flux.py` · sha256:71a02f24e5bf · sujo
- `edicoes/2026-10-19-dev-telegram/post.md` · sha256:496bdc83a6fe · sujo
- `edicoes/2026-10-19-dev-telegram/vigia.sh` · sha256:10ded91110cc · sujo
- `edicoes/2026-10-19-fim-capitalismo/capa/pedido.txt` · sha256:9c85d4257fc5 · sujo
- `edicoes/2026-10-19-fim-capitalismo/falas.json` · sha256:7659ba4e773e · sujo
- `edicoes/2026-10-19-fim-capitalismo/ficha.yaml` · sha256:4e8a4eb755c4 · sujo
- `edicoes/2026-10-19-gestao-formacao/capa/pedido.txt` · sha256:8948f62bba6a · sujo
- `edicoes/2026-10-19-gestao-formacao/falas.json` · sha256:00231bda4db7 · sujo
- `edicoes/2026-10-19-gestao-formacao/ficha.yaml` · sha256:266432729dec · sujo
- `edicoes/2026-10-19-gestao-repo/capa/pedido.txt` · sha256:4fdfbfd82a24 · sujo
- `edicoes/2026-10-19-gestao-repo/falas.json` · sha256:f71d90be34e3 · sujo
- `edicoes/2026-10-19-gestao-repo/ficha.yaml` · sha256:c19f97e0284f · sujo
- `edicoes/2026-10-19-gestao-tecnico/capa/pedido.txt` · sha256:1c4e8c8761da · sujo
- `edicoes/2026-10-19-gestao-tecnico/falas.json` · sha256:af87566fb342 · sujo
- `edicoes/2026-10-19-gestao-tecnico/ficha.yaml` · sha256:b4ce24095294 · sujo
- `edicoes/2026-10-19-ia-de-elite/capa/pedido.txt` · sha256:f79cf5fbff8a · sujo
- `edicoes/2026-10-19-ia-de-elite/falas.json` · sha256:dc914ca5083d · sujo
- `edicoes/2026-10-19-ia-de-elite/ficha.yaml` · sha256:164f2cbec10d · sujo
- `edicoes/2026-10-19-ia-decide-renda/capa/pedido.txt` · sha256:fb7654254a8f · sujo
- `edicoes/2026-10-19-ia-decide-renda/falas.json` · sha256:1882209d7a0e · sujo
- `edicoes/2026-10-19-ia-decide-renda/ficha.yaml` · sha256:6a78f7fe2b7f · sujo
- `edicoes/2026-10-19-ia-offline/capa/pedido.txt` · sha256:6aebb78a4523 · sujo
- `edicoes/2026-10-19-ia-offline/falas.json` · sha256:d9d9eca72138 · sujo
- `edicoes/2026-10-19-ia-offline/ficha.yaml` · sha256:c6dfc1290845 · sujo
- `edicoes/2026-10-19-identidade-ia/capa/pedido.txt` · sha256:aea28415869e · sujo
- `edicoes/2026-10-19-identidade-ia/falas.json` · sha256:c947ebe20440 · sujo
- `edicoes/2026-10-19-identidade-ia/ficha.yaml` · sha256:bdbdd26de687 · sujo
- `edicoes/2026-10-19-kit-14-dias/capa/pedido.txt` · sha256:7280bd9bc10d · sujo
- `edicoes/2026-10-19-kit-14-dias/falas.json` · sha256:aad7a216ae8d · sujo
- `edicoes/2026-10-19-kit-14-dias/ficha.yaml` · sha256:5e93b048f9d6 · sujo
- `edicoes/2026-10-19-loopr-formacao/capa/pedido.txt` · sha256:744e1d16fe55 · sujo
- `edicoes/2026-10-19-loopr-formacao/capa/prompts-imagegen.json` · sha256:736b695151b4 · sujo
- `edicoes/2026-10-19-loopr-formacao/falas.json` · sha256:44e73da6b0aa · sujo
- `edicoes/2026-10-19-loopr-formacao/ficha.yaml` · sha256:fb58b6889f66 · sujo
- `edicoes/2026-10-19-loopr-repo/capa/pedido.txt` · sha256:574d142d9e67 · sujo
- `edicoes/2026-10-19-loopr-repo/falas.json` · sha256:2b90f53fc7bf · sujo
- `edicoes/2026-10-19-loopr-repo/ficha.yaml` · sha256:b8ecb55e5dbb · sujo
- `edicoes/2026-10-19-loopr-tecnico/capa/pedido.txt` · sha256:c0537bad2552 · sujo
- `edicoes/2026-10-19-loopr-tecnico/capa/prompts-imagegen.json` · sha256:4e0ca2fc970b · sujo
- `edicoes/2026-10-19-loopr-tecnico/falas.json` · sha256:9fa56f11cda4 · sujo
- `edicoes/2026-10-19-loopr-tecnico/ficha.yaml` · sha256:fa3cb8dea913 · sujo
- `edicoes/2026-10-19-plano-90-dias/capa/codex-p2.log` · sha256:ac1c72bde383 · sujo
- `edicoes/2026-10-19-plano-90-dias/capa/pedido-p2.txt` · sha256:dc31a4bbe664 · sujo
- `edicoes/2026-10-19-plano-90-dias/capa/pedido.txt` · sha256:0b30ba3b89b5 · sujo
- `edicoes/2026-10-19-plano-90-dias/falas.json` · sha256:9770c1e4a61d · sujo
- `edicoes/2026-10-19-plano-90-dias/plano-critica.json` · sha256:3a38fd3da18d · sujo
- `edicoes/2026-10-19-prof2030-formacao/capa/pedido.txt` · sha256:d7a2518be829 · sujo
- `edicoes/2026-10-19-prof2030-formacao/capa/prompts-imagegen.txt` · sha256:b0834d094927 · sujo
- `edicoes/2026-10-19-prof2030-formacao/falas.json` · sha256:38eeda759009 · sujo
- `edicoes/2026-10-19-prof2030-formacao/ficha.yaml` · sha256:6bb863ed2a76 · sujo
- `edicoes/2026-10-19-prof2030-repo/capa/pedido.txt` · sha256:039829e4ad37 · sujo
- `edicoes/2026-10-19-prof2030-repo/capa/prompts-imagegen.json` · sha256:5d124ce97f20 · sujo
- `edicoes/2026-10-19-prof2030-repo/falas.json` · sha256:5751424ebc1e · sujo
- `edicoes/2026-10-19-prof2030-repo/ficha.yaml` · sha256:a991dd44ee6b · sujo
- `edicoes/2026-10-19-prof2030-tecnico/capa/pedido.txt` · sha256:15ab87a73a47 · sujo
- `edicoes/2026-10-19-prof2030-tecnico/falas.json` · sha256:bcae553cd712 · sujo
- `edicoes/2026-10-19-prof2030-tecnico/ficha.yaml` · sha256:5477a69f5606 · sujo
- `edicoes/2026-10-19-r7e-para-r7ex/capa/pedido.txt` · sha256:cd31f2f46baf · sujo
- `edicoes/2026-10-19-r7e-para-r7ex/capa/prompts-imagegen.txt` · sha256:688494cb2298 · sujo
- `edicoes/2026-10-19-r7e-para-r7ex/falas.json` · sha256:3211568604b1 · sujo
- `edicoes/2026-10-19-r7e-para-r7ex/ficha.yaml` · sha256:8a73c21a12be · sujo
<!-- handoff-estado:fim -->
