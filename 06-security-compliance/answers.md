# Gabarito comentado

### P06-01 — C
**USE CATALOG, USE SCHEMA e SELECT na tabela necessária.**

Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.

### P06-02 — C
**Permissão adequada no notebook/job e privilégios de dados independentes.**

ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.

### P06-03 — B
**Política ABAC com tag governada e função de máscara apropriada.**

Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.

### P06-04 — C
**Row filter governado que avalia a identidade/região permitida.**

Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.

### P06-05 — C
**Column mask aplicável ao campo sensível e controle de acesso à origem.**

Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.

### P06-06 — B
**Tokenização ou hash controlado com análise do risco de reidentificação.**

Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.

### P06-07 — B
**Revisar controles de todas as camadas e impedir PII indevida nos logs.**

Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.

### P06-08 — A
**Mapear cópias e histórico, excluir registros autorizados e executar purge/retention conforme política.**

DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.

### P06-09 — A
**Executar com service principal controlado e privilégios mínimos.**

Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.

### P06-10 — B
**Usar secret gerenciado e acessar em runtime sem imprimir.**

Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.

### P06-11 — A
**Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.**

Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.

### P06-12 — B
**ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.**

ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.

### P06-13 — C
**Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.**

Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.

### P06-14 — C
**Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.**

Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.

### P06-15 — C
**Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.**

Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.

### P06-16 — A
**Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.**

Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.

### P06-17 — B
**Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.**

Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.

### P06-18 — C
**DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.**

DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.

### P06-19 — A
**Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.**

Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.

### P06-20 — C
**Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.**

Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.

### P06-21 — C
**Testar SELECT autorizado e tentativa de alteração negada.**

Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace. A evidência proposta é: Testar SELECT autorizado e tentativa de alteração negada.

### P06-22 — C
**Testar acesso de leitura e ausência de permissão de gerenciamento.**

ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado. A evidência proposta é: Testar acesso de leitura e ausência de permissão de gerenciamento.

### P06-23 — A
**Testar acesso de principal autorizado e não autorizado em objetos tagueados.**

Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute. A evidência proposta é: Testar acesso de principal autorizado e não autorizado em objetos tagueados.

### P06-24 — A
**Testar duas identidades com regiões diferentes.**

Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos. A evidência proposta é: Testar duas identidades com regiões diferentes.

### P06-25 — B
**Verificar valor mascarado para usuário restrito e integral para autorizado.**

Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos. A evidência proposta é: Verificar valor mascarado para usuário restrito e integral para autorizado.

### P06-26 — A
**Verificar consistência de token e que não revela diretamente o valor original.**

Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves. A evidência proposta é: Verificar consistência de token e que não revela diretamente o valor original.

### P06-27 — D
**Testar amostras sintéticas e inspecionar saídas e logs autorizados.**

Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos. A evidência proposta é: Testar amostras sintéticas e inspecionar saídas e logs autorizados.

### P06-28 — C
**Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.**

DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados. A evidência proposta é: Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.

### P06-29 — D
**Validar execução sob identidade de serviço em ambiente não produtivo.**

Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes. A evidência proposta é: Validar execução sob identidade de serviço em ambiente não produtivo.

### P06-30 — A
**Verificar que código, logs e artefatos não contêm o valor do segredo.**

Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores. A evidência proposta é: Verificar que código, logs e artefatos não contêm o valor do segredo.
