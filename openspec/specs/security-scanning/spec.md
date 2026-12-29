# security-scanning Specification

## Purpose
Mantém visíveis as vulnerabilidades das dependências e do código do projeto (no GitHub e no lint),
sem ferramenta externa e sem ampliar as permissões dos workflows existentes.

## Requirements

### Requirement: Atualização de dependências automatizada
O repositório DEVE ter o Dependabot configurado para propor, toda semana, atualizações das
dependências Python, npm, do Dockerfile, das imagens do Compose e das Actions dos workflows. Os PRs
DEVEM seguir o padrão de commit do projeto (`chore(deps)`) e as atualizações de minor e patch de um
mesmo ecossistema DEVEM chegar agrupadas em um único PR. O Dependabot NÃO DEVE propor mudança de
versão major ou minor do Django, de major do Node, de major do PostgreSQL nem de major ou minor do
Python da imagem base, para o projeto permanecer nas versões que adotou: trocá-las exige migração
(dados, no caso do banco) e é decisão humana.

#### Cenário: Versão nova de uma dependência
- **QUANDO** sai uma versão nova de uma dependência sem regra de ignorar
- **ENTÃO** o Dependabot abre um PR de atualização na semana seguinte
- **E** o CI roda nesse PR como em qualquer outro

#### Cenário: Restrição de versão respeitada
- **QUANDO** sai uma versão major ou minor do Django (por exemplo, 6.1)
- **ENTÃO** o Dependabot não abre PR dela
- **E** os patches da linha adotada (5.2.x) continuam chegando

#### Cenário: Node em major nova
- **QUANDO** sai uma major do Node (por exemplo, 26) para a imagem do serviço `css`
- **ENTÃO** o Dependabot não abre PR dela, e adotá-la continua sendo decisão humana

#### Cenário: PostgreSQL em major nova
- **QUANDO** sai uma major do PostgreSQL (por exemplo, 18) para a imagem do serviço `db`
- **ENTÃO** o Dependabot não abre PR dela
- **E** subir de major continua sendo uma migração planejada dos dados

#### Cenário: Python em versão nova
- **QUANDO** sai uma major ou minor do Python (por exemplo, 3.13) para a imagem do `Dockerfile`
- **ENTÃO** o Dependabot não abre PR dela, e adotá-la continua sendo decisão humana

#### Cenário: Várias atualizações pequenas
- **QUANDO** há mais de uma atualização de minor ou patch no mesmo ecossistema
- **ENTÃO** elas chegam num único PR agrupado, com título no padrão `chore(deps)`

### Requirement: Alertas de segurança de dependências
O repositório DEVE manter ativos os alertas e as atualizações de segurança do Dependabot, para que
uma versão com vulnerabilidade conhecida seja sinalizada e receba PR de correção sem esperar a
rotina semanal.

#### Cenário: Dependência com vulnerabilidade publicada
- **QUANDO** uma versão em uso passa a constar numa base pública de vulnerabilidades
- **ENTÃO** o GitHub registra o alerta na aba Security
- **E** o Dependabot abre o PR de correção quando existe versão corrigida

### Requirement: Análise estática de segurança do código
O repositório DEVE rodar a análise do CodeQL sobre o código Python, o JavaScript e os workflows do
GitHub Actions a cada pull request, a cada push na `main` e em rotina semanal, e DEVE publicar os
achados em Security → Code scanning.

#### Cenário: PR com código vulnerável
- **QUANDO** um PR introduz um padrão vulnerável detectado pelo CodeQL (por exemplo, dado do usuário
  concatenado numa consulta SQL)
- **ENTÃO** o achado aparece como anotação no PR e na aba Code scanning

#### Cenário: Uma análise por linguagem
- **QUANDO** um PR é aberto ou atualizado
- **ENTÃO** o CodeQL analisa separadamente o Python, o JavaScript e os workflows
- **E** a falha na análise de uma linguagem não cancela as outras

#### Cenário: Rotina semanal
- **QUANDO** chega o horário semanal agendado
- **ENTÃO** o CodeQL analisa a `main` mesmo sem push novo, para pegar consultas atualizadas

### Requirement: Permissões mínimas nos workflows de segurança
O workflow do CodeQL DEVE declarar a permissão `security-events: write` somente no job que a usa.
Os demais workflows NÃO DEVEM ganhar permissão de escrita por causa desta capacidade, e nenhum
segredo do repositório DEVE ser necessário para a varredura.

#### Cenário: Permissões do CI existente
- **QUANDO** o workflow `CI` roda depois desta change
- **ENTÃO** ele continua apenas com `contents: read`

#### Cenário: PR vindo do Dependabot
- **QUANDO** o CI roda num PR aberto pelo Dependabot, que não recebe segredos do repositório
- **ENTÃO** os jobs de qualidade, testes e OpenSpec executam normalmente

### Requirement: Achados tratados com justificativa
Um alerta novo do CodeQL DEVE bloquear o merge na `main` quando for de segurança com severidade alta
ou crítica, ou de nível erro, sem exceção para o dono do repositório. Os demais achados NÃO DEVEM
bloquear o merge. Um achado descartado DEVE registrar o motivo (falso positivo, usado só em testes ou
risco aceito) no próprio alerta do GitHub.

#### Cenário: Alerta grave
- **QUANDO** um PR introduz um alerta de segurança com severidade alta ou crítica, ou de nível erro
- **ENTÃO** o merge fica bloqueado, inclusive para o dono do repositório

#### Cenário: Alerta de severidade menor
- **QUANDO** um PR introduz só alertas abaixo desse limite (por exemplo, de severidade média)
- **ENTÃO** eles aparecem no PR e na aba Code scanning, sem bloquear o merge

#### Cenário: Falso positivo
- **QUANDO** um achado é avaliado e não representa risco real
- **ENTÃO** ele é descartado na aba Code scanning com o motivo e um comentário

### Requirement: Lint de segurança do código
O lint DEVE incluir as regras de segurança `S` e DEVE bloquear o commit e o CI quando uma delas for
violada em código de produção. Testes NÃO DEVEM ser reprovados por `assert`, senha fixa de fixture ou
leitura de XML controlado. Toda exceção em código de produção DEVE vir com `noqa` e justificativa.

#### Cenário: Padrão inseguro em código de produção
- **QUANDO** um arquivo fora de testes usa um padrão que a regra marca (por exemplo, `mark_safe`)
- **ENTÃO** o lint reprova, com arquivo e linha

#### Cenário: Exceção justificada
- **QUANDO** o uso é seguro e o `noqa` traz o motivo
- **ENTÃO** o lint passa e o motivo fica visível na revisão

#### Cenário: Testes
- **QUANDO** um teste usa `assert` ou uma senha de fixture
- **ENTÃO** o lint não reprova
