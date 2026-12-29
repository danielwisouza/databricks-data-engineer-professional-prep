# Databricks Data Engineer Professional — Study & Recertification

> Trilha independente de preparação avançada, continuação do [Data Engineer Associate](https://github.com/danielwisouza/databricks-data-engineer-associate-prep). Objetivo: renovar a certificação, consolidar experiência em produção e construir portfólio reproduzível com dados sintéticos.

**Guia:** atualizado em 09/10/2026; conferido em 29/12/2026. Confira novamente duas semanas antes da prova.

## 1. Sobre a prova

| Característica | Professional — exame completo |
|---|---|
| Questões pontuadas | 60 de múltipla escolha; questões não pontuadas adicionais podem existir |
| Duração | 120 minutos |
| Valor de referência | US$ 200 + tributos aplicáveis |
| Formato | Supervisionada, online ou centro de teste; sem consulta |
| Idioma | O guia de outubro lista inglês; a página menciona outros idiomas. Confirme opções no agendamento. |
| Pré-requisito | Nenhum obrigatório; um ano de prática recomendado |
| Validade | 2 anos; o guia orienta realizar o exame vigente para recertificar |

Não pressuponha voucher gratuito para a Professional nem modalidade reduzida. Confirme as condições, data-limite e modalidade na sua conta. O corte oficial não é publicado. Os critérios deste repo são metas pessoais.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Página da certificação](https://www.databricks.com/learn/certification/data-engineer-professional)
- [Databricks Academy](https://customer-academy.databricks.com/)
- [Documentação](https://docs.databricks.com/)
- [Free Edition](https://www.databricks.com/learn/free-edition)

## 2. Roadmap por domínio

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

## 3. Como estudar

1. Antes de consultar material, responda o diagnóstico. Explique por que cada alternativa está correta ou incorreta.
2. Leia a teoria de cada módulo e valide conceitos na documentação atual.
3. Faça o lab no workspace de estudo. Registre limites de licença, região, compute, runtime ou permissões. Nunca use dados ou credenciais de clientes.
4. Faça as 30 questões do módulo (caso, raciocínio e validação) e registre erros em [docs/error-log.md](docs/error-log.md).
5. Faça commits de implementações próprias e evidências; não coloque resultados não executados no portfólio.
6. Realize dois simulados de 60 questões em 120 minutos. Os simulados são amostras distintas do banco de treino, portanto pratique sem consultar o gabarito e interprete resultados considerando exposição prévia.

**Cronograma:** [25/01–07/03/2027](docs/study-plan.md), após as quatro semanas do Associate. Meta pessoal: pelo menos 51/60 (85%) em dois simulados e revisão oral dos erros.

## 4. Estrutura

```
databricks-data-engineer-professional-prep/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── .agents/skills/databricks-professional-tutor/
├── .claude/skills/databricks-professional-tutor/
├── 01-developing-code/
├── 02-data-ingestion/
├── 03-data-manipulation/
├── 04-monitoring-alerting/
├── 05-cost-performance/
├── 06-security-compliance/
├── 07-data-governance/
├── 08-debugging-deploying/
├── 09-data-modeling/
├── docs/
├── mock-exams/
├── project/
├── datasets/
└── .gitignore
```

Cada módulo tem README, PowerPoint editável e PDF correspondente (47 slides), 30 questões originais, gabarito comentado e laboratório. São 270 questões no banco e 423 slides nos nove módulos.

## 5. Tutor híbrido

Use Codex na raiz:

```text
$databricks-professional-tutor Leia o progresso e inicie o módulo 01. Faça uma questão por vez, peça minha justificativa e atualize o registro quando eu responder.
```

No Claude Code, use o comando/prompt equivalente e `CLAUDE.md`; no ChatGPT Projects, anexe `docs/tutor/Tutor_Professional_ChatGPT.md` e o módulo atual. Nunca revele respostas antes da tentativa.

## 6. GitHub

Crie um repositório vazio com o nome `databricks-data-engineer-professional-prep` e revise os arquivos antes de publicar:

```powershell
git init
git add .
git commit -m "docs: initialize professional certification study roadmap"
git branch -M main
git remote add origin https://github.com/danielwisouza/databricks-data-engineer-professional-prep.git
git push -u origin main
```

Se o remoto já contiver arquivos, integre as mudanças antes do push; não force sobrescrita.

## 7. Aviso

Material independente: questões autorais, não são perguntas reais nem dumps da prova. Recursos variam por edição, cloud, região e permissões. Consulte a documentação antes de executar exemplos que alterem objetos ou tenham custo.
