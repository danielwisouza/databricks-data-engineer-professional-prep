# Databricks Data Engineer Professional

**[Daniel Willians](https://danielwisouza.com) · 9 módulos · 6 semanas · [Trilha Associate](https://github.com/danielwisouza/databricks-data-engineer-associate-prep)**

Você já constrói pipelines em SQL ou PySpark? Aqui você vai investigar falhas, medir custos e justificar decisões de arquitetura. Use o projeto para mostrar como seu pipeline se recupera de uma falha e como você verificou o resultado.

[Comece pelo módulo 01](01-developing-code/README.md) · [Projeto prático](project/README.md) · [Simulados](mock-exams/README.md)

## Primeira aula sugerida

**O job falhou depois de gravar os dados. É seguro executar de novo?**

1. Simule um lote com os pedidos 101 e 102. Considere que a gravação terminou, mas a tarefa falhou antes de registrar o sucesso.
2. Compare duas estratégias para repetir o lote. A primeira sempre adiciona linhas. A segunda insere apenas pedidos cujo identificador ainda não existe no destino.
3. Escreva um teste que valide a quantidade de linhas e a unicidade da chave após duas execuções.

**Resultado esperado** — Com o destino inicialmente vazio e uma linha por pedido na origem, a primeira estratégia gera quatro linhas e a segunda mantém duas. Se o valor do pedido 102 mudar, que regra você usaria para distinguir uma correção de um evento atrasado?

## Plano de estudo sugerido

| Semana | Módulos | O que demonstrar |
|---|---|---|
| 1 | 01 | Isolar a lógica de transformação e testar a repetição de um lote. |
| 2 | 01 e 02 | Recuperar uma carga interrompida e conferir as chaves processadas. |
| 3 | 03 e 04 | Separar registros inválidos e definir quando um alerta exige intervenção. |
| 4 | 05 e 06 | Comparar duas execuções com os mesmos dados e testar acesso a uma coluna sensível. |
| 5 | 07 a 09 | Documentar a granularidade da tabela final, publicar em desenvolvimento e ensaiar a recuperação. |
| 6 | Revisão | Resolver dois simulados em dias diferentes e justificar as decisões mais difíceis. |

Use um ambiente de laboratório com dados fictícios. Registre no [diário de erros](docs/error-log.md) a hipótese, o teste e o resultado observado. Guarde suas anotações em uma cópia própria e mantenha credenciais e dados de clientes fora do Git.

## Módulos e pesos de referência

| # | Domínio | Peso |
|---|---|---:|
| 01 | [Developing Code for Data Processing](01-developing-code/README.md) | 23% |
| 02 | [Data Ingestion & Acquisition](02-data-ingestion/README.md) | 12% |
| 03 | [Data Manipulation](03-data-manipulation/README.md) | 12% |
| 04 | [Monitoring and Alerting](04-monitoring-alerting/README.md) | 10% |
| 05 | [Cost & Performance Optimization](05-cost-performance/README.md) | 15% |
| 06 | [Data Security & Compliance](06-security-compliance/README.md) | 8% |
| 07 | [Data Governance](07-data-governance/README.md) | 5% |
| 08 | [Debugging and Deploying](08-debugging-deploying/README.md) | 10% |
| 09 | [Data Modeling](09-data-modeling/README.md) | 5% |

## Preparação para a certificação

Confira a versão vigente do guia oficial antes de agendar a prova. Os dados abaixo refletem o material de referência do repositório.

| Característica | Professional — exame completo |
|---|---|
| Questões pontuadas | 60 de múltipla escolha; questões não pontuadas adicionais podem existir |
| Duração | 120 minutos |
| Valor de referência | US$ 200 + tributos aplicáveis |
| Formato | Supervisionada, online ou centro de teste; sem consulta |
| Idioma | O guia de outubro lista inglês; a página menciona outros idiomas. Confirme opções no agendamento. |
| Pré-requisito | Nenhum obrigatório; um ano de prática recomendado |
| Validade | 2 anos; o guia orienta realizar o exame vigente para recertificar |

Não pressuponha voucher gratuito para a Professional nem modalidade reduzida. Confirme as condições, data-limite e modalidade na sua conta. O corte oficial não é publicado. Use os simulados para identificar lacunas.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Página da certificação](https://www.databricks.com/learn/certification/data-engineer-professional)
- [Databricks Academy](https://customer-academy.databricks.com/)
- [Documentação](https://docs.databricks.com/)
- [Free Edition](https://www.databricks.com/learn/free-edition)

## Tutor opcional

No Codex, abra sua cópia do repositório e use o pedido abaixo.

```text
$databricks-professional-tutor Leia o progresso e inicie o módulo 01. Faça uma questão por vez, peça minha justificativa e atualize o registro quando eu responder.
```

No Claude Code, use o comando/prompt equivalente e `CLAUDE.md`; no ChatGPT Projects, anexe `docs/tutor/Tutor_Professional_ChatGPT.md` e o módulo atual. Nunca revele respostas antes da tentativa.

## Material complementar

O [cronograma original do autor](docs/study-plan.md) inclui datas pessoais e sugestões de sessões. Para começar em qualquer data, siga as semanas acima.

Material educacional independente, sem afiliação à Databricks. As questões são autorais. O desempenho nos exercícios não garante aprovação.
