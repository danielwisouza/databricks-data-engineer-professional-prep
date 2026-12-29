# Gabarito comentado

### P05-01 — A
**Managed tables com manutenção e predictive optimization aplicáveis.**

Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.

### P05-02 — A
**Predictive Optimization respeitando requisitos e políticas de retenção.**

Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

### P05-03 — D
**Deletion vectors com compatibilidade verificada.**

Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.

### P05-04 — B
**Liquid clustering com chaves alinhadas ao workload.**

Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.

### P05-05 — D
**CLUSTER BY AUTO quando elegível, com validação de desempenho.**

Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.

### P05-06 — C
**Cache de dados apropriado e comparação de execuções quentes/frias.**

Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

### P05-07 — A
**Ler CDF com ponto inicial válido e aplicar mudanças idempotentes.**

CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.

### P05-08 — B
**Verificar seletividade, estatísticas, layout e predicados no query profile.**

Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.

### P05-09 — C
**Identificar skew no Spark UI e avaliar estratégia de join/reparticionamento.**

Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.

### P05-10 — D
**Reavaliar particionamento de alta cardinalidade e consolidar layout adequado.**

Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.

### P05-11 — D
**Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.**

Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.

### P05-12 — D
**Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.**

Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

### P05-13 — C
**Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.**

Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.

### P05-14 — A
**Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.**

Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.

### P05-15 — C
**Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.**

Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.

### P05-16 — D
**Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.**

Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

### P05-17 — A
**CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.**

CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.

### P05-18 — D
**Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.**

Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.

### P05-19 — D
**Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.**

Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.

### P05-20 — B
**Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.**

Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.

### P05-21 — D
**Confirmar elegibilidade e mecanismo de manutenção da tabela.**

Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados. A evidência proposta é: Confirmar elegibilidade e mecanismo de manutenção da tabela.

### P05-22 — A
**Verificar configuração e histórico de manutenção de objetos elegíveis.**

Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela. A evidência proposta é: Verificar configuração e histórico de manutenção de objetos elegíveis.

### P05-23 — A
**Comparar arquivos afetados e métricas de escrita em laboratório.**

Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior. A evidência proposta é: Comparar arquivos afetados e métricas de escrita em laboratório.

### P05-24 — A
**Medir leitura de arquivos e tempo para filtros representativos.**

Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento. A evidência proposta é: Medir leitura de arquivos e tempo para filtros representativos.

### P05-25 — A
**Confirmar elegibilidade e métricas após manutenção.**

Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela. A evidência proposta é: Confirmar elegibilidade e métricas após manutenção.

### P05-26 — B
**Comparar primeira execução e leitura repetida mantendo condições equivalentes.**

Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso. A evidência proposta é: Comparar primeira execução e leitura repetida mantendo condições equivalentes.

### P05-27 — A
**Alterar e excluir registros e conferir metadados de mudanças.**

CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes. A evidência proposta é: Alterar e excluir registros e conferir metadados de mudanças.

### P05-28 — B
**Comparar arquivos/bytes lidos antes e depois de ajuste.**

Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos. A evidência proposta é: Comparar arquivos/bytes lidos antes e depois de ajuste.

### P05-29 — A
**Comparar duração e bytes por tarefa e verificar distribuição de chaves.**

Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição. A evidência proposta é: Comparar duração e bytes por tarefa e verificar distribuição de chaves.

### P05-30 — B
**Medir número e distribuição de tamanhos de arquivos.**

Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério. A evidência proposta é: Medir número e distribuição de tamanhos de arquivos.
