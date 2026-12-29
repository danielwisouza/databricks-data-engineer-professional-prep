# Questões originais — módulo 06

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P06-01
Analistas devem consultar uma única tabela sem editar dados. Qual concessão?
- A. Account admin para todos.
- B. MODIFY sem necessidade.
- C. USE CATALOG, USE SCHEMA e SELECT na tabela necessária.
- D. ALL PRIVILEGES em todos os catálogos.

### P06-02
Um usuário pode ver um notebook mas não deve alterar job produtivo. O que configurar?
- A. Incluir segredo no notebook.
- B. Conceder ownership de toda a conta.
- C. Permissão adequada no notebook/job e privilégios de dados independentes.
- D. Apenas GRANT SELECT na tabela para controlar job.

### P06-03
Centenas de colunas classificadas como sensíveis precisam de máscara padronizada. Qual arquitetura?
- A. Editar manualmente todos os notebooks consumidores.
- B. Política ABAC com tag governada e função de máscara apropriada.
- C. Criar senha compartilhada para dados sensíveis.
- D. Remover tags após carga.

### P06-04
Uma equipe de região Sul só pode ver linhas da própria região. Qual mecanismo?
- A. Exportar CSV integral para a equipe.
- B. Column mask em valor monetário apenas.
- C. Row filter governado que avalia a identidade/região permitida.
- D. Repassar toda tabela e pedir filtro manual.

### P06-05
Usuários podem ver transações, mas não os números de documento completos. Qual proteção?
- A. Row filter sem avaliação de coluna.
- B. Enviar número completo para todos.
- C. Column mask aplicável ao campo sensível e controle de acesso à origem.
- D. Drop de todas as transações.

### P06-06
Um identificador precisa permitir agrupamento sem expor o valor original. Qual abordagem avaliar?
- A. Exibir identificador original.
- B. Tokenização ou hash controlado com análise do risco de reidentificação.
- C. Armazenar a chave junto a todos os consumidores.
- D. Apenas renomear coluna.

### P06-07
O pipeline mascara PII em Gold, mas logs registram conteúdo original. Qual correção?
- A. Mascarar apenas título do dashboard.
- B. Revisar controles de todas as camadas e impedir PII indevida nos logs.
- C. Aumentar retenção de logs indefinidamente.
- D. Manter logs públicos sem restrição.

### P06-08
Um direito de exclusão exige remoção de dados conforme política. Qual sequência?
- A. Mapear cópias e histórico, excluir registros autorizados e executar purge/retention conforme política.
- B. Apagar somente metadados de usuário.
- C. Executar VACUUM zero horas em produção sem análise.
- D. Alterar apenas texto do relatório.

### P06-09
Um job falha quando o criador sai da empresa. Qual melhoria?
- A. Executar com service principal controlado e privilégios mínimos.
- B. Usar conta admin de todos os ambientes.
- C. Compartilhar senha pessoal do criador.
- D. Desabilitar auditoria.

### P06-10
A integração necessita senha de API, mas o notebook está versionado. Qual opção?
- A. Gravar senha no README.
- B. Usar secret gerenciado e acessar em runtime sem imprimir.
- C. Codificar Base64 no Git.
- D. Enviar senha em saída de job.

### P06-11
Qual descrição técnica corresponde melhor a Least privilege?
- A. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.
- B. Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.
- C. Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.
- D. Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.

### P06-12
Qual descrição técnica corresponde melhor a ACL de workspace?
- A. Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.
- B. ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.
- C. Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.
- D. Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.

### P06-13
Qual descrição técnica corresponde melhor a ABAC?
- A. DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.
- B. Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.
- C. Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.
- D. Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.

### P06-14
Qual descrição técnica corresponde melhor a Row filters?
- A. Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.
- B. Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.
- C. Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.
- D. ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.

### P06-15
Qual descrição técnica corresponde melhor a Column masks?
- A. ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.
- B. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.
- C. Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.
- D. Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.

### P06-16
Qual descrição técnica corresponde melhor a Pseudonimização?
- A. Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.
- B. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.
- C. ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.
- D. Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.

### P06-17
Qual descrição técnica corresponde melhor a PII em batch e streaming?
- A. Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.
- B. Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.
- C. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.
- D. Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.

### P06-18
Qual descrição técnica corresponde melhor a Retenção e purge?
- A. Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.
- B. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.
- C. DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.
- D. Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.

### P06-19
Qual descrição técnica corresponde melhor a Identidade de execução?
- A. Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.
- B. DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.
- C. Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.
- D. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.

### P06-20
Qual descrição técnica corresponde melhor a Secrets?
- A. Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.
- B. ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.
- C. Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.
- D. DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.

### P06-21
Qual evidência de laboratório é mais diretamente adequada para validar Least privilege?
- A. Validar execução sob identidade de serviço em ambiente não produtivo.
- B. Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.
- C. Testar SELECT autorizado e tentativa de alteração negada.
- D. Verificar que código, logs e artefatos não contêm o valor do segredo.

### P06-22
Qual evidência de laboratório é mais diretamente adequada para validar ACL de workspace?
- A. Testar acesso de principal autorizado e não autorizado em objetos tagueados.
- B. Verificar consistência de token e que não revela diretamente o valor original.
- C. Testar acesso de leitura e ausência de permissão de gerenciamento.
- D. Validar execução sob identidade de serviço em ambiente não produtivo.

### P06-23
Qual evidência de laboratório é mais diretamente adequada para validar ABAC?
- A. Testar acesso de principal autorizado e não autorizado em objetos tagueados.
- B. Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.
- C. Testar duas identidades com regiões diferentes.
- D. Testar SELECT autorizado e tentativa de alteração negada.

### P06-24
Qual evidência de laboratório é mais diretamente adequada para validar Row filters?
- A. Testar duas identidades com regiões diferentes.
- B. Testar acesso de leitura e ausência de permissão de gerenciamento.
- C. Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.
- D. Testar acesso de principal autorizado e não autorizado em objetos tagueados.

### P06-25
Qual evidência de laboratório é mais diretamente adequada para validar Column masks?
- A. Testar acesso de leitura e ausência de permissão de gerenciamento.
- B. Verificar valor mascarado para usuário restrito e integral para autorizado.
- C. Verificar consistência de token e que não revela diretamente o valor original.
- D. Testar amostras sintéticas e inspecionar saídas e logs autorizados.

### P06-26
Qual evidência de laboratório é mais diretamente adequada para validar Pseudonimização?
- A. Verificar consistência de token e que não revela diretamente o valor original.
- B. Validar execução sob identidade de serviço em ambiente não produtivo.
- C. Testar acesso de principal autorizado e não autorizado em objetos tagueados.
- D. Testar acesso de leitura e ausência de permissão de gerenciamento.

### P06-27
Qual evidência de laboratório é mais diretamente adequada para validar PII em batch e streaming?
- A. Verificar consistência de token e que não revela diretamente o valor original.
- B. Testar acesso de leitura e ausência de permissão de gerenciamento.
- C. Validar execução sob identidade de serviço em ambiente não produtivo.
- D. Testar amostras sintéticas e inspecionar saídas e logs autorizados.

### P06-28
Qual evidência de laboratório é mais diretamente adequada para validar Retenção e purge?
- A. Verificar consistência de token e que não revela diretamente o valor original.
- B. Testar amostras sintéticas e inspecionar saídas e logs autorizados.
- C. Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.
- D. Testar duas identidades com regiões diferentes.

### P06-29
Qual evidência de laboratório é mais diretamente adequada para validar Identidade de execução?
- A. Verificar valor mascarado para usuário restrito e integral para autorizado.
- B. Testar acesso de leitura e ausência de permissão de gerenciamento.
- C. Testar amostras sintéticas e inspecionar saídas e logs autorizados.
- D. Validar execução sob identidade de serviço em ambiente não produtivo.

### P06-30
Qual evidência de laboratório é mais diretamente adequada para validar Secrets?
- A. Verificar que código, logs e artefatos não contêm o valor do segredo.
- B. Verificar consistência de token e que não revela diretamente o valor original.
- C. Testar acesso de principal autorizado e não autorizado em objetos tagueados.
- D. Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.
