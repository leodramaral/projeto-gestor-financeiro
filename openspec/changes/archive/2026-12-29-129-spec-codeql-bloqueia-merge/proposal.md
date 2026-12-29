# Proposal

## Why

O PR #125 (Issue #124) ampliou o CodeQL e passou a usá-lo como regra de merge, sem atualizar a spec
`security-scanning`. Ela ainda diz que a análise cobre só o Python e que os achados **não devem**
bloquear o merge, o contrário do que foi decidido e está em vigor. Quem ler a spec pode concluir que
o ruleset está errado e desfazê-lo. Origem: Issue #129.

## What Changes

- A análise estática passa a ser descrita com as três linguagens que o `codeql.yml` já analisa:
  Python, JavaScript e os workflows do GitHub Actions.
- Um alerta novo de segurança com severidade alta ou crítica, ou de nível erro, **bloqueia** o merge,
  inclusive para o dono do repositório. Os demais continuam sem bloquear.
- A exigência de registrar o motivo ao descartar um achado não muda.

Fora do escopo: qualquer mudança em código, workflow ou ruleset (já estão como a spec passa a
descrever); o teste de migração e as regras de aprovação do #125, que não contradizem nenhuma spec;
e os demais itens do diagnóstico do quality gate.

## Capabilities

### New Capabilities

### Modified Capabilities
- `security-scanning`: a análise estática cobre também JavaScript e workflows, e os alertas graves
  bloqueiam o merge.

## Impact

- Só `openspec/specs/security-scanning/spec.md`. O `README.md` e o `AGENTS.md` já descrevem o
  comportamento atual.
