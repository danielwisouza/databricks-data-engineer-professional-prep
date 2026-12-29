# Módulo 07 — Data Governance (5%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/data-governance/unity-catalog/)

## Teoria e situações de produção

### 1. Hierarquia UC
Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.

**Decisão prática:** Dados da área Financeiro devem ser separados de Marketing em schemas/catalogs. Qual desenho? Estruturar hierarquia e grants para cada domínio e grupo.

**Como comprovar:** Testar acesso entre domínios com grupos distintos.

### 2. USE CATALOG
USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.

**Decisão prática:** Um usuário recebeu USE CATALOG mas não consegue consultar tabela. O que revisar? USE SCHEMA e SELECT no objeto, além dos grants já existentes.

**Como comprovar:** Testar consulta após aplicar apenas os grants necessários.

### 3. USE SCHEMA
USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.

**Decisão prática:** O usuário tem SELECT no objeto mas erro ao acessar schema. Qual autorização investigar? USE SCHEMA e USE CATALOG associados ao caminho.

**Como comprovar:** Verificar grants nos níveis catálogo, schema e tabela.

### 4. Herança SELECT
Privilégios aplicáveis no catálogo ou schema podem alcançar objetos atuais e futuros dentro do escopo. Não significam ownership e exigem privilégios de uso necessários.

**Decisão prática:** Uma equipe deve consultar todas as tabelas presentes e futuras de um schema autorizado. Qual concessão avaliar? SELECT no schema, com USE CATALOG e USE SCHEMA adequados.

**Como comprovar:** Criar tabela de teste no schema e verificar leitura do grupo.

### 5. Ownership
Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.

**Decisão prática:** O owner de um schema deixa a empresa. Qual gestão evita dependência pessoal? Transferir ownership para grupo responsável e documentar grants.

**Como comprovar:** Verificar owner e acesso dos grupos após transferência autorizada.

### 6. Tags
Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant.

**Decisão prática:** A empresa quer encontrar tabelas relacionadas a vendas e identificar dados críticos. O que adicionar? Tags com taxonomia e governança definidas.

**Como comprovar:** Pesquisar objetos por tag e conferir consistência da classificação.

### 7. Comentários
Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.

**Decisão prática:** Um analista não sabe se uma coluna representa venda bruta ou líquida. Qual melhoria? Adicionar comentários/documentação de definição de negócio e origem.

**Como comprovar:** Revisar comentários com responsável e verificar descoberta.

### 8. Linhagem
A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação.

**Decisão prática:** Uma coluna de Silver será removida e é preciso identificar impacto em consumidores. O que consultar? Linhagem registrada e dependências complementares do projeto.

**Como comprovar:** Comparar consumidores registrados com código e dashboards conhecidos.

### 9. Privilégios por grupo
Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.

**Decisão prática:** Um analista saiu do grupo de projeto mas seu acesso persiste. O que verificar? Grants diretos, grupos adicionais e privilégios herdados.

**Como comprovar:** Inspecionar caminho efetivo de autorização e validar revogação.

### 10. Descoberta com governança
Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.

**Decisão prática:** Um usuário encontra uma tabela sensível pelo catálogo mas precisa de aprovação para ler. Qual comportamento esperado? Descoberta/metadata não equivale a SELECT; pedido deve seguir governança.

**Como comprovar:** Verificar metadata visível e leitura negada sem grant.

## Checklist
- [ ] Hierarquia UC
- [ ] USE CATALOG
- [ ] USE SCHEMA
- [ ] Herança SELECT
- [ ] Ownership
- [ ] Tags
- [ ] Comentários
- [ ] Linhagem
- [ ] Privilégios por grupo
- [ ] Descoberta com governança

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
