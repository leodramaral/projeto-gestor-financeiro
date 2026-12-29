# Tasks

## 1. Conferência da spec com o repositório

- [x] 1.1 Conferir que as linguagens, os gatilhos e o `fail-fast: false` do `.github/workflows/codeql.yml` batem com o requisito "Análise estática de segurança do código"; verificar lendo o arquivo
- [x] 1.2 Conferir que a regra `code_scanning` do ruleset `main` usa `high_or_higher` e `errors` e que o ruleset não tem bypass; verificar com `gh api repos/{owner}/{repo}/rulesets/24369252`
- [x] 1.3 Conferir que o `README.md` e o `AGENTS.md` não contradizem a spec nova; verificar com `grep -n CodeQL README.md AGENTS.md`

## 2. Verificação

- [x] 2.1 Rodar `openspec validate --all` e `uvx pre-commit run --all-files` e confirmar sucesso

## Workflow follow-up

- Arquivar a change na branch, antes do PR, e conferir o diff de `openspec/specs/security-scanning/spec.md`.
