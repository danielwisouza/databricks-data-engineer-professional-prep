# Questões originais — módulo 05

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P05-01
Uma equipe mantém rotinas manuais em dezenas de tabelas e quer reduzir manutenção operacional. O que avaliar?
- A. Managed tables com manutenção e predictive optimization aplicáveis.
- B. Desligar registros de execução.
- C. Criar uma rotina manual por usuário.
- D. Transformar tabelas em arquivos sem catálogo.

### P05-02
A equipe precisa automatizar manutenção de tabelas managed. Qual opção avaliar?
- A. Predictive Optimization respeitando requisitos e políticas de retenção.
- B. Overwrite diário independente do volume.
- C. Acesso ao storage sem governança.
- D. VACUUM zero horas em todos os objetos.

### P05-03
Um Delta grande recebe pequenas exclusões frequentes. Qual técnica pode reduzir reescrita imediata?
- A. Converter tabela em CSV.
- B. Particionar por ID único.
- C. Aumentar retenção de logs para reescrever mais arquivos.
- D. Deletion vectors com compatibilidade verificada.

### P05-04
Consultas de uma tabela grande mudaram de filtros por data para cliente e região. Qual estratégia avaliar?
- A. Particionar por todos os IDs distintos.
- B. Liquid clustering com chaves alinhadas ao workload.
- C. Criar um arquivo por cliente individual.
- D. Forçar ZORDER e clustering simultaneamente.

### P05-05
Uma tabela managed tem workload variável e a equipe não quer manter chaves manualmente. O que avaliar?
- A. Hardcode de uma partição por segundo.
- B. Coletar todas as linhas no driver.
- C. Remover toda telemetria de consulta.
- D. CLUSTER BY AUTO quando elegível, com validação de desempenho.

### P05-06
Consultas repetem leitura dos mesmos arquivos em compute compatível. Qual técnica pode reduzir I/O remoto?
- A. Desabilitar cache e sempre baixar arquivos.
- B. Aumentar tamanho dos dados sem necessidade.
- C. Cache de dados apropriado e comparação de execuções quentes/frias.
- D. VACUUM antes de cada leitura.

### P05-07
Uma tabela atualiza pedidos existentes e o consumidor só quer mudanças posteriores a uma versão. Qual opção?
- A. Ler CDF com ponto inicial válido e aplicar mudanças idempotentes.
- B. Excluir a tabela após cada consumo.
- C. Tratar updates como append sem chave.
- D. Reler todos os pedidos diariamente sem necessidade.

### P05-08
Uma consulta filtrada lê quase todos os arquivos. Qual análise inicial?
- A. Aumentar memória do driver por padrão.
- B. Verificar seletividade, estatísticas, layout e predicados no query profile.
- C. Trocar SQL por loop Python.
- D. Reduzir precisão das métricas sem análise.

### P05-09
Uma tarefa de join fica muito mais lenta que as demais e concentra uma chave. Qual abordagem?
- A. Usar CROSS JOIN para distribuir igualmente.
- B. Ignorar a tarefa lenta.
- C. Identificar skew no Spark UI e avaliar estratégia de join/reparticionamento.
- D. Aumentar número de arquivos pequenos sem análise.

### P05-10
Uma tabela pequena recebe poucos registros por ID e ficou com milhares de partições. Qual recomendação?
- A. Eliminar métricas de tamanho de arquivo.
- B. Adicionar mais partições por timestamp único.
- C. Manter um arquivo por registro.
- D. Reavaliar particionamento de alta cardinalidade e consolidar layout adequado.

### P05-11
Qual descrição técnica corresponde melhor a UC managed tables?
- A. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- B. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- C. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.
- D. Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.

### P05-12
Qual descrição técnica corresponde melhor a Predictive Optimization?
- A. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- B. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.
- C. Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.
- D. Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

### P05-13
Qual descrição técnica corresponde melhor a Deletion vectors?
- A. Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.
- B. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.
- C. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- D. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

### P05-14
Qual descrição técnica corresponde melhor a Liquid clustering?
- A. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- B. Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.
- C. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- D. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.

### P05-15
Qual descrição técnica corresponde melhor a CLUSTER BY AUTO?
- A. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- B. Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.
- C. Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.
- D. Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.

### P05-16
Qual descrição técnica corresponde melhor a Cache?
- A. Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.
- B. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- C. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- D. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

### P05-17
Qual descrição técnica corresponde melhor a Change Data Feed?
- A. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.
- B. Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.
- C. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- D. Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.

### P05-18
Qual descrição técnica corresponde melhor a Data skipping e file pruning?
- A. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.
- B. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- C. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.
- D. Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.

### P05-19
Qual descrição técnica corresponde melhor a Shuffle e skew?
- A. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- B. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.
- C. Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.
- D. Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.

### P05-20
Qual descrição técnica corresponde melhor a Partições, ZORDER e clustering?
- A. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- B. Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.
- C. Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.
- D. Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

### P05-21
Qual evidência de laboratório é mais diretamente adequada para validar UC managed tables?
- A. Comparar duração e bytes por tarefa e verificar distribuição de chaves.
- B. Comparar arquivos afetados e métricas de escrita em laboratório.
- C. Comparar arquivos/bytes lidos antes e depois de ajuste.
- D. Confirmar elegibilidade e mecanismo de manutenção da tabela.

### P05-22
Qual evidência de laboratório é mais diretamente adequada para validar Predictive Optimization?
- A. Verificar configuração e histórico de manutenção de objetos elegíveis.
- B. Comparar arquivos afetados e métricas de escrita em laboratório.
- C. Confirmar elegibilidade e mecanismo de manutenção da tabela.
- D. Comparar duração e bytes por tarefa e verificar distribuição de chaves.

### P05-23
Qual evidência de laboratório é mais diretamente adequada para validar Deletion vectors?
- A. Comparar arquivos afetados e métricas de escrita em laboratório.
- B. Confirmar elegibilidade e métricas após manutenção.
- C. Medir número e distribuição de tamanhos de arquivos.
- D. Confirmar elegibilidade e mecanismo de manutenção da tabela.

### P05-24
Qual evidência de laboratório é mais diretamente adequada para validar Liquid clustering?
- A. Medir leitura de arquivos e tempo para filtros representativos.
- B. Verificar configuração e histórico de manutenção de objetos elegíveis.
- C. Medir número e distribuição de tamanhos de arquivos.
- D. Comparar arquivos afetados e métricas de escrita em laboratório.

### P05-25
Qual evidência de laboratório é mais diretamente adequada para validar CLUSTER BY AUTO?
- A. Confirmar elegibilidade e métricas após manutenção.
- B. Comparar primeira execução e leitura repetida mantendo condições equivalentes.
- C. Medir leitura de arquivos e tempo para filtros representativos.
- D. Alterar e excluir registros e conferir metadados de mudanças.

### P05-26
Qual evidência de laboratório é mais diretamente adequada para validar Cache?
- A. Alterar e excluir registros e conferir metadados de mudanças.
- B. Comparar primeira execução e leitura repetida mantendo condições equivalentes.
- C. Confirmar elegibilidade e métricas após manutenção.
- D. Medir leitura de arquivos e tempo para filtros representativos.

### P05-27
Qual evidência de laboratório é mais diretamente adequada para validar Change Data Feed?
- A. Alterar e excluir registros e conferir metadados de mudanças.
- B. Comparar arquivos/bytes lidos antes e depois de ajuste.
- C. Comparar arquivos afetados e métricas de escrita em laboratório.
- D. Comparar duração e bytes por tarefa e verificar distribuição de chaves.

### P05-28
Qual evidência de laboratório é mais diretamente adequada para validar Data skipping e file pruning?
- A. Medir número e distribuição de tamanhos de arquivos.
- B. Comparar arquivos/bytes lidos antes e depois de ajuste.
- C. Comparar duração e bytes por tarefa e verificar distribuição de chaves.
- D. Comparar arquivos afetados e métricas de escrita em laboratório.

### P05-29
Qual evidência de laboratório é mais diretamente adequada para validar Shuffle e skew?
- A. Comparar duração e bytes por tarefa e verificar distribuição de chaves.
- B. Comparar primeira execução e leitura repetida mantendo condições equivalentes.
- C. Medir número e distribuição de tamanhos de arquivos.
- D. Confirmar elegibilidade e mecanismo de manutenção da tabela.

### P05-30
Qual evidência de laboratório é mais diretamente adequada para validar Partições, ZORDER e clustering?
- A. Comparar primeira execução e leitura repetida mantendo condições equivalentes.
- B. Medir número e distribuição de tamanhos de arquivos.
- C. Confirmar elegibilidade e mecanismo de manutenção da tabela.
- D. Alterar e excluir registros e conferir metadados de mudanças.
