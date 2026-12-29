# Questões originais — módulo 07

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P07-01
Dados da área Financeiro devem ser separados de Marketing em schemas/catalogs. Qual desenho?
- A. Conceder acesso global para simplificar.
- B. Estruturar hierarquia e grants para cada domínio e grupo.
- C. Colocar tudo em tabelas temporárias no driver.
- D. Remover metastore.

### P07-02
Um usuário recebeu USE CATALOG mas não consegue consultar tabela. O que revisar?
- A. Aumentar o tamanho da tabela.
- B. Executar notebook localmente.
- C. USE SCHEMA e SELECT no objeto, além dos grants já existentes.
- D. Habilitar cache.

### P07-03
O usuário tem SELECT no objeto mas erro ao acessar schema. Qual autorização investigar?
- A. Alterar formato para CSV.
- B. A ingestão por Auto Loader.
- C. USE SCHEMA e USE CATALOG associados ao caminho.
- D. Somente tamanho de cluster.

### P07-04
Uma equipe deve consultar todas as tabelas presentes e futuras de um schema autorizado. Qual concessão avaliar?
- A. Grant somente em tabela temporária.
- B. SELECT no schema, com USE CATALOG e USE SCHEMA adequados.
- C. MODIFY em todos os catálogos.
- D. Ownership de toda a conta.

### P07-05
O owner de um schema deixa a empresa. Qual gestão evita dependência pessoal?
- A. Compartilhar conta pessoal.
- B. Atribuir ownership a todos os analistas.
- C. Transferir ownership para grupo responsável e documentar grants.
- D. Remover todas as tabelas.

### P07-06
A empresa quer encontrar tabelas relacionadas a vendas e identificar dados críticos. O que adicionar?
- A. Tags com taxonomia e governança definidas.
- B. Nome aleatório sem documentação.
- C. Conceder SELECT global.
- D. Senhas em comentários.

### P07-07
Um analista não sabe se uma coluna representa venda bruta ou líquida. Qual melhoria?
- A. Adicionar comentários/documentação de definição de negócio e origem.
- B. Colocar token de API no comentário.
- C. Renomear coluna aleatoriamente.
- D. Dar acesso admin ao analista.

### P07-08
Uma coluna de Silver será removida e é preciso identificar impacto em consumidores. O que consultar?
- A. Linhagem registrada e dependências complementares do projeto.
- B. Apenas contagem de linhas da tabela.
- C. Excluir primeiro e esperar reclamações.
- D. Somente orçamento do workspace.

### P07-09
Um analista saiu do grupo de projeto mas seu acesso persiste. O que verificar?
- A. Cache de dados como única causa.
- B. Tipo de arquivo do notebook.
- C. Tamanho do catálogo.
- D. Grants diretos, grupos adicionais e privilégios herdados.

### P07-10
Um usuário encontra uma tabela sensível pelo catálogo mas precisa de aprovação para ler. Qual comportamento esperado?
- A. Descoberta/metadata não equivale a SELECT; pedido deve seguir governança.
- B. Comentários dão ownership.
- C. Tabelas sensíveis devem sempre ser copiadas.
- D. Qualquer resultado de pesquisa concede SELECT.

### P07-11
Qual descrição técnica corresponde melhor a Hierarquia UC?
- A. Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant.
- B. Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.
- C. USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.
- D. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.

### P07-12
Qual descrição técnica corresponde melhor a USE CATALOG?
- A. Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.
- B. Privilégios aplicáveis no catálogo ou schema podem alcançar objetos atuais e futuros dentro do escopo. Não significam ownership e exigem privilégios de uso necessários.
- C. Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.
- D. USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.

### P07-13
Qual descrição técnica corresponde melhor a USE SCHEMA?
- A. Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.
- B. USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.
- C. USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.
- D. Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.

### P07-14
Qual descrição técnica corresponde melhor a Herança SELECT?
- A. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.
- B. Privilégios aplicáveis no catálogo ou schema podem alcançar objetos atuais e futuros dentro do escopo. Não significam ownership e exigem privilégios de uso necessários.
- C. USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.
- D. USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.

### P07-15
Qual descrição técnica corresponde melhor a Ownership?
- A. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.
- B. Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.
- C. Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.
- D. USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.

### P07-16
Qual descrição técnica corresponde melhor a Tags?
- A. Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.
- B. Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant.
- C. Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.
- D. Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.

### P07-17
Qual descrição técnica corresponde melhor a Comentários?
- A. Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.
- B. Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.
- C. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.
- D. A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação.

### P07-18
Qual descrição técnica corresponde melhor a Linhagem?
- A. A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação.
- B. Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.
- C. Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.
- D. USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.

### P07-19
Qual descrição técnica corresponde melhor a Privilégios por grupo?
- A. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.
- B. Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.
- C. Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.
- D. Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.

### P07-20
Qual descrição técnica corresponde melhor a Descoberta com governança?
- A. Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.
- B. Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.
- C. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.
- D. USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.

### P07-21
Qual evidência de laboratório é mais diretamente adequada para validar Hierarquia UC?
- A. Criar tabela de teste no schema e verificar leitura do grupo.
- B. Testar acesso entre domínios com grupos distintos.
- C. Verificar metadata visível e leitura negada sem grant.
- D. Comparar consumidores registrados com código e dashboards conhecidos.

### P07-22
Qual evidência de laboratório é mais diretamente adequada para validar USE CATALOG?
- A. Pesquisar objetos por tag e conferir consistência da classificação.
- B. Testar acesso entre domínios com grupos distintos.
- C. Testar consulta após aplicar apenas os grants necessários.
- D. Inspecionar caminho efetivo de autorização e validar revogação.

### P07-23
Qual evidência de laboratório é mais diretamente adequada para validar USE SCHEMA?
- A. Verificar metadata visível e leitura negada sem grant.
- B. Verificar grants nos níveis catálogo, schema e tabela.
- C. Testar consulta após aplicar apenas os grants necessários.
- D. Inspecionar caminho efetivo de autorização e validar revogação.

### P07-24
Qual evidência de laboratório é mais diretamente adequada para validar Herança SELECT?
- A. Verificar grants nos níveis catálogo, schema e tabela.
- B. Criar tabela de teste no schema e verificar leitura do grupo.
- C. Pesquisar objetos por tag e conferir consistência da classificação.
- D. Inspecionar caminho efetivo de autorização e validar revogação.

### P07-25
Qual evidência de laboratório é mais diretamente adequada para validar Ownership?
- A. Verificar owner e acesso dos grupos após transferência autorizada.
- B. Inspecionar caminho efetivo de autorização e validar revogação.
- C. Verificar metadata visível e leitura negada sem grant.
- D. Pesquisar objetos por tag e conferir consistência da classificação.

### P07-26
Qual evidência de laboratório é mais diretamente adequada para validar Tags?
- A. Inspecionar caminho efetivo de autorização e validar revogação.
- B. Criar tabela de teste no schema e verificar leitura do grupo.
- C. Pesquisar objetos por tag e conferir consistência da classificação.
- D. Revisar comentários com responsável e verificar descoberta.

### P07-27
Qual evidência de laboratório é mais diretamente adequada para validar Comentários?
- A. Testar acesso entre domínios com grupos distintos.
- B. Verificar grants nos níveis catálogo, schema e tabela.
- C. Revisar comentários com responsável e verificar descoberta.
- D. Verificar owner e acesso dos grupos após transferência autorizada.

### P07-28
Qual evidência de laboratório é mais diretamente adequada para validar Linhagem?
- A. Revisar comentários com responsável e verificar descoberta.
- B. Pesquisar objetos por tag e conferir consistência da classificação.
- C. Criar tabela de teste no schema e verificar leitura do grupo.
- D. Comparar consumidores registrados com código e dashboards conhecidos.

### P07-29
Qual evidência de laboratório é mais diretamente adequada para validar Privilégios por grupo?
- A. Pesquisar objetos por tag e conferir consistência da classificação.
- B. Inspecionar caminho efetivo de autorização e validar revogação.
- C. Comparar consumidores registrados com código e dashboards conhecidos.
- D. Criar tabela de teste no schema e verificar leitura do grupo.

### P07-30
Qual evidência de laboratório é mais diretamente adequada para validar Descoberta com governança?
- A. Pesquisar objetos por tag e conferir consistência da classificação.
- B. Criar tabela de teste no schema e verificar leitura do grupo.
- C. Verificar metadata visível e leitura negada sem grant.
- D. Revisar comentários com responsável e verificar descoberta.
