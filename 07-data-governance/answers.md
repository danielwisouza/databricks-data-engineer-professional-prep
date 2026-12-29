# Gabarito comentado

### P07-01 — B
**Estruturar hierarquia e grants para cada domínio e grupo.**

Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.

### P07-02 — C
**USE SCHEMA e SELECT no objeto, além dos grants já existentes.**

USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.

### P07-03 — C
**USE SCHEMA e USE CATALOG associados ao caminho.**

USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.

### P07-04 — B
**SELECT no schema, com USE CATALOG e USE SCHEMA adequados.**

Privilégios aplicáveis no catálogo ou schema podem alcançar objetos atuais e futuros dentro do escopo. Não significam ownership e exigem privilégios de uso necessários.

### P07-05 — C
**Transferir ownership para grupo responsável e documentar grants.**

Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.

### P07-06 — A
**Tags com taxonomia e governança definidas.**

Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant.

### P07-07 — A
**Adicionar comentários/documentação de definição de negócio e origem.**

Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.

### P07-08 — A
**Linhagem registrada e dependências complementares do projeto.**

A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação.

### P07-09 — D
**Grants diretos, grupos adicionais e privilégios herdados.**

Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.

### P07-10 — A
**Descoberta/metadata não equivale a SELECT; pedido deve seguir governança.**

Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.

### P07-11 — B
**Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.**

Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.

### P07-12 — D
**USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.**

USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.

### P07-13 — C
**USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.**

USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.

### P07-14 — B
**Privilégios aplicáveis no catálogo ou schema podem alcançar objetos atuais e futuros dentro do escopo. Não significam ownership e exigem privilégios de uso necessários.**

Privilégios aplicáveis no catálogo ou schema podem alcançar objetos atuais e futuros dentro do escopo. Não significam ownership e exigem privilégios de uso necessários.

### P07-15 — B
**Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.**

Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.

### P07-16 — B
**Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant.**

Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant.

### P07-17 — C
**Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.**

Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.

### P07-18 — A
**A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação.**

A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação.

### P07-19 — B
**Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.**

Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.

### P07-20 — B
**Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.**

Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.

### P07-21 — B
**Testar acesso entre domínios com grupos distintos.**

Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis. A evidência proposta é: Testar acesso entre domínios com grupos distintos.

### P07-22 — C
**Testar consulta após aplicar apenas os grants necessários.**

USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas. A evidência proposta é: Testar consulta após aplicar apenas os grants necessários.

### P07-23 — B
**Verificar grants nos níveis catálogo, schema e tabela.**

USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo. A evidência proposta é: Verificar grants nos níveis catálogo, schema e tabela.

### P07-24 — B
**Criar tabela de teste no schema e verificar leitura do grupo.**

Privilégios aplicáveis no catálogo ou schema podem alcançar objetos atuais e futuros dentro do escopo. Não significam ownership e exigem privilégios de uso necessários. A evidência proposta é: Criar tabela de teste no schema e verificar leitura do grupo.

### P07-25 — A
**Verificar owner e acesso dos grupos após transferência autorizada.**

Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado. A evidência proposta é: Verificar owner e acesso dos grupos após transferência autorizada.

### P07-26 — C
**Pesquisar objetos por tag e conferir consistência da classificação.**

Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant. A evidência proposta é: Pesquisar objetos por tag e conferir consistência da classificação.

### P07-27 — C
**Revisar comentários com responsável e verificar descoberta.**

Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados. A evidência proposta é: Revisar comentários com responsável e verificar descoberta.

### P07-28 — D
**Comparar consumidores registrados com código e dashboards conhecidos.**

A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação. A evidência proposta é: Comparar consumidores registrados com código e dashboards conhecidos.

### P07-29 — B
**Inspecionar caminho efetivo de autorização e validar revogação.**

Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos. A evidência proposta é: Inspecionar caminho efetivo de autorização e validar revogação.

### P07-30 — C
**Verificar metadata visível e leitura negada sem grant.**

Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada. A evidência proposta é: Verificar metadata visível e leitura negada sem grant.
