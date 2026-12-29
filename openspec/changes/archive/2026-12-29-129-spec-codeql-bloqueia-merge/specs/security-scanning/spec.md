# Spec Delta

## MODIFIED Requirements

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
