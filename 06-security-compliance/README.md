# Módulo 06 — Data Security & Compliance (8%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/)

## Teoria e situações de produção

### 1. Least privilege
Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.

**Decisão prática:** Analistas devem consultar uma única tabela sem editar dados. Qual concessão? USE CATALOG, USE SCHEMA e SELECT na tabela necessária.

**Como comprovar:** Testar SELECT autorizado e tentativa de alteração negada.

### 2. ACL de workspace
ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.

**Decisão prática:** Um usuário pode ver um notebook mas não deve alterar job produtivo. O que configurar? Permissão adequada no notebook/job e privilégios de dados independentes.

**Como comprovar:** Testar acesso de leitura e ausência de permissão de gerenciamento.

### 3. ABAC
Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.

**Decisão prática:** Centenas de colunas classificadas como sensíveis precisam de máscara padronizada. Qual arquitetura? Política ABAC com tag governada e função de máscara apropriada.

**Como comprovar:** Testar acesso de principal autorizado e não autorizado em objetos tagueados.

### 4. Row filters
Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.

**Decisão prática:** Uma equipe de região Sul só pode ver linhas da própria região. Qual mecanismo? Row filter governado que avalia a identidade/região permitida.

**Como comprovar:** Testar duas identidades com regiões diferentes.

### 5. Column masks
Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.

**Decisão prática:** Usuários podem ver transações, mas não os números de documento completos. Qual proteção? Column mask aplicável ao campo sensível e controle de acesso à origem.

**Como comprovar:** Verificar valor mascarado para usuário restrito e integral para autorizado.

### 6. Pseudonimização
Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.

**Decisão prática:** Um identificador precisa permitir agrupamento sem expor o valor original. Qual abordagem avaliar? Tokenização ou hash controlado com análise do risco de reidentificação.

**Como comprovar:** Verificar consistência de token e que não revela diretamente o valor original.

### 7. PII em batch e streaming
Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.

**Decisão prática:** O pipeline mascara PII em Gold, mas logs registram conteúdo original. Qual correção? Revisar controles de todas as camadas e impedir PII indevida nos logs.

**Como comprovar:** Testar amostras sintéticas e inspecionar saídas e logs autorizados.

### 8. Retenção e purge
DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.

**Decisão prática:** Um direito de exclusão exige remoção de dados conforme política. Qual sequência? Mapear cópias e histórico, excluir registros autorizados e executar purge/retention conforme política.

**Como comprovar:** Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.

### 9. Identidade de execução
Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.

**Decisão prática:** Um job falha quando o criador sai da empresa. Qual melhoria? Executar com service principal controlado e privilégios mínimos.

**Como comprovar:** Validar execução sob identidade de serviço em ambiente não produtivo.

### 10. Secrets
Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.

**Decisão prática:** A integração necessita senha de API, mas o notebook está versionado. Qual opção? Usar secret gerenciado e acessar em runtime sem imprimir.

**Como comprovar:** Verificar que código, logs e artefatos não contêm o valor do segredo.

## Checklist
- [ ] Least privilege
- [ ] ACL de workspace
- [ ] ABAC
- [ ] Row filters
- [ ] Column masks
- [ ] Pseudonimização
- [ ] PII em batch e streaming
- [ ] Retenção e purge
- [ ] Identidade de execução
- [ ] Secrets

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
