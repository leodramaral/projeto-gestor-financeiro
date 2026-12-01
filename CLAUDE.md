# CLAUDE.md

Este arquivo orienta o Claude Code neste repositório. As instruções do projeto — comandos,
arquitetura, convenções — vivem em `AGENTS.md`, a **fonte única** compartilhada com outras
ferramentas de agente. Ao aprender algo novo sobre o projeto, atualize **`AGENTS.md`**, não este
arquivo.

@AGENTS.md

## Específico do Claude Code

Skills do OpenSpec geradas por `openspec update` (desde o 2.x não há mais comandos `/opsx:*`).
Moram em `.agents/skills/`, e `.claude/skills/openspec*` são links simbólicos para lá
(`skillsScope: project` no `openspec/config.yaml`):

| Skill | Uso |
|---|---|
| `/openspec` | Ponto de entrada: responde dúvidas e encaminha para a skill certa |
| `/openspec-explore` | Investiga antes de propor |
| `/openspec-propose` | Cria uma change nova com todos os artefatos |
| `/openspec-update-change` | Ajusta artefatos de uma change em andamento |
| `/openspec-apply-change` | Implementa as tasks pendentes do `tasks.md` |
| `/openspec-sync-specs` | Sincroniza specs |
| `/openspec-archive-change` | Arquiva a change e mescla os deltas em `openspec/specs/` |

Se as skills não aparecerem, rode `openspec update` e reinicie o Claude Code.

### Skills do repositório

Em `.claude/skills/`, espelhadas em `.agents/skills/` (as duas cópias são versionadas e precisam
ficar idênticas — ao editar uma, copie para a outra):

| Skill | Uso |
|---|---|
| `git-commit` | staging + mensagem em Conventional Commits a partir do diff, com confirmação antes de commitar. O escopo é o **número da Issue** (`chore(#1): ...`). |
| `fechar-change` | leva uma change implementada até o PR: verificação, a pergunta "já está pronta para arquivar?", commit via `git-commit`, push e abertura do PR — sem perguntar se deve abrir. |
| `revisar-codigo` | revisa um PR aberto: um juiz em subagente aplica a rubrica da skill (`rubric.md`: cada cenário da spec com teste que o prove, testes que passam com o código quebrado, severidade ancorada), o `scripts/verify_citations.py` da própria skill confere as citações, cada hipótese é verificada no código e, aprovado o rascunho, publica apontamentos inline por criticidade (🔴/🟡/🟢) com assinatura. O que está fora do escopo do PR vira proposta de Issue. |
| `tratar-review` | trata os comentários recebidos no nosso PR: triagem com recomendação, o usuário decide, correção verificada, commit via `git-commit`, push e resposta em cada comentário citando o commit. |

As skills `openspec*` não seguem essa regra de cópia: são geradas por `openspec update` em
`.agents/skills/`, chegam a `.claude/skills/` por link simbólico e não são editadas à mão.
