# Olist E-Commerce | SQL, Analytics e Ciência de Dados

Projeto de portfólio de **engenharia, análise e ciência de dados** com o [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). O objetivo é transformar dados transacionais em indicadores de negócio, evoluindo de **PostgreSQL e SQL** para **Python, Power BI e Machine Learning**.

**Status:** banco de dados, qualidade dos dados, **EDA SQL (20/20)**, **EDA Python (A01–A08 e C01)** e **Power BI (três dashboards)** concluídos no escopo definido. **Machine Learning em andamento:** preparação e validação do dataset em SQL concluídas; treinamento e avaliação em Python pendentes.

## Tecnologias

- **Utilizadas:** PostgreSQL 16, SQL, DBeaver, Docker, Ubuntu Server, Python 3.12, Poetry, pandas, SQLAlchemy, Matplotlib, Jupyter, Power BI (Power Query, DAX e PBIP), Git e GitHub.
- **Próxima etapa:** Machine Learning em Python (scikit-learn previsto).

## Arquitetura de dados

```text
9 arquivos CSV (Olist)
         |
         v
PostgreSQL: olist_ecommerce
    |-- raw        Dados originais preservados (TEXT)
    |-- analytics  Tipagem, transformações e relacionamentos
    |-- bi         Views dimensionais e fatos para Power BI
    `-- ml         View consolidada para Machine Learning
         |
         v
   Análise exploratória SQL (concluída)
         |
         v
   Python / EDA e validação (concluída)
         |
         +--> Power BI / modelo dimensional e três dashboards (concluído)
         `--> Machine Learning / dataset SQL validado; modelagem Python pendente
```

A ingestão inicial foi realizada via DBeaver. O banco é executado em servidor próprio com Docker, com acesso remoto por túnel SSH. Os CSVs originais e as credenciais não são versionados.

## Resultados alcançados

- **9 tabelas** carregadas na camada `raw` (**1.550.922 linhas somadas**, não pedidos únicos) e transformadas na camada `analytics`.
- Tipos adequados, chaves primárias e relacionamentos implementados nas tabelas analíticas.
- **261.831 ocorrências excedentes** removidas de `geolocation` com deduplicação por combinação de cinco atributos; **738.332 registros** na camada analítica.
- **610 categorias vazias** em `products` normalizadas para `NULL`.
- **2 categorias** acrescentadas à referência analítica para preservar o relacionamento com produtos, com tradução não disponível mantida como `NULL`.
- Auditoria de **reconciliação e completude das 9 tabelas** documentada. Foram identificadas ausências em datas operacionais de pedidos e strings vazias em comentários de avaliações, sem correções arbitrárias.
- **EDA SQL concluída:** 20 perguntas de negócio sobre pedidos, produtos, clientes, vendedores, pagamentos, entregas e avaliações.
- **Principais indicadores comerciais (pedidos entregues):** 96.478 pedidos; **110.197 itens**; **R$ 13,22 milhões** em produtos (sem frete); **R$ 159,83** de ticket médio (com frete); **93.358** clientes únicos.
- **Pagamentos e satisfação:** **R$ 15,42 milhões** em pagamentos registrados; **96.361** registros de avaliação, dos quais **78,93%** têm notas 4 ou 5.
- **EDA Python concluída (A01–A08):** análise comercial, evolução mensal, ranking e concentração de categorias, distribuição por UF, logística e relação entre atrasos e avaliações. Conexão ao PostgreSQL com SQLAlchemy e junções validadas conforme a granularidade.
- **Power BI concluído:** cinco views SQL no schema `bi` (`dim_cliente`, `dim_produto`, `dim_vendedor`, `fato_vendas` e `fato_pedidos`), modelo dimensional com relacionamentos 1:N e filtro unidirecional, calendário `Dim_Data`, medidas DAX e três páginas interativas: **Vendas (Financeiro)**, **Entregas** e **Evolução**.
- **Preparação ML em SQL concluída:** view no schema `ml` com 96.452 pedidos distintos, quatro features e target binária; 6.532 pedidos atrasados (6,77%).
- **Reconciliação SQL × Python:** **R$ 13.221.498,11** em produtos, **R$ 2.198.275,64** em frete, **R$ 15.419.773,75** em produtos + frete e **R$ 159,83** de ticket médio.
- **Destaques da EDA Python:** pico mensal de produtos em novembro/2017 (**R$ 987.765,37**); 10 categorias líderes respondem por **62,43%** da receita de produtos; São Paulo lidera o faturamento (**R$ 5.067.633,16**).
- **Logística e satisfação (EDA Python):** entre **96.470** pedidos entregues com datas válidas, tempo médio de entrega de **12,56 dias** e **6.534** atrasos (**6,77%**), pela comparação de **dias de calendário**. Entre **95.824** pedidos com avaliação associada, a nota média foi **4,29** no prazo e **2,27** com atraso. A associação observada não demonstra causalidade.
- **Atenção à comparabilidade:** a EDA SQL registrou **7.826** entregas após a data estimada; a EDA Python contou **6.534** após normalizar as datas para o dia de calendário e excluir 8 entregas sem data efetiva. As contagens usam critérios diferentes e não devem ser apresentadas como uma mesma métrica.

> **Escopo da auditoria:** as verificações realizadas não equivalem a uma certificação completa de unicidade, consistência de negócio ou integridade de todos os atributos. Novas investigações ocorrerão apenas quando relevantes para os indicadores.

## Dashboards Power BI

O relatório Power BI foi desenvolvido a partir das views do schema `bi`, com calendário DAX, medidas centralizadas na tabela `_medidas`, segmentadores interativos e navegação entre três páginas. O projeto editável está em [`power_bi/olist_ecommerce.pbip`](power_bi/olist_ecommerce.pbip).

### 1. Vendas — Financeiro

Visão comercial dos **pedidos entregues**, com faturamento de produtos, valor do frete, valor total, quantidade de pedidos e ticket médio. Inclui evolução mensal do faturamento, cinco principais categorias, cinco estados com maior faturamento e participação de produtos versus frete.

**INSERIR IMAGEM 01 — Dashboard Vendas (página “Financeiro” do Power BI).** Salve a captura como `images/financeiro.png`.

![Dashboard 01 — Vendas (Financeiro)](images/financeiro.png)

### 2. Entregas — Desempenho logístico

Apresenta distribuição dos pedidos por status, volume de entregas, pedidos em transporte e cancelamentos, taxa de entrega, classificação **no prazo versus atrasada** e distribuição por estado. A classificação de prazo considera **dias de calendário**; dos 96.478 pedidos entregues, **89.936** foram classificados no prazo, **6.534** em atraso e **8** não classificados por ausência da data efetiva de entrega.

**INSERIR IMAGEM 02 — Dashboard Entregas (página “Entregas” do Power BI).** Salve a captura como `images/entregas.png`.

![Dashboard 02 — Entregas](images/entregas.png)

### 3. Evolução — Indicadores ao longo do tempo

Acompanha faturamento de produtos, pedidos entregues, ticket médio e variação percentual do faturamento em relação ao período equivalente do ano anterior. Os gráficos apresentam a evolução mensal de faturamento, pedidos e ticket médio. O indicador de variação utiliza `SAMEPERIODLASTYEAR()` e fica em branco quando não há um único ano no contexto ou não existe base válida para comparação.

**INSERIR IMAGEM 03 — Dashboard Evolução (página “Evolução” do Power BI).** Salve a captura como `images/evolucao.png`.

![Dashboard 03 — Evolução](images/evolucao.png)

**Nota metodológica:** os gráficos temporais utilizam a **data da compra** como referência; pedidos entregues são agrupados pelo mês da compra, e não pelo mês da entrega efetiva. Na comparação entre 2018 e 2017, o recorte **janeiro a agosto** permite confrontar períodos equivalentes. Os valores são derivados do dataset histórico da Olist, não de operações atuais.

**Como adicionar as imagens:** crie `images/dashboards/` caso a pasta ainda não exista; exporte ou capture cada página do Power BI em PNG; salve os três arquivos com os nomes indicados acima. Os links Markdown já estão preparados e passarão a renderizar as capturas no GitHub após o commit dos arquivos. Enquanto os PNGs não forem adicionados, o GitHub exibirá referências de imagem não encontradas.

## Machine Learning — Previsão de atrasos nas entregas

**Objetivo:** classificação binária do risco de atraso no momento da aprovação do pedido, utilizando dados históricos de pedidos entregues.

A view `ml.vw_dataset_atraso_entregas`, construída a partir de `analytics.orders` e `analytics.order_items`, consolida um registro por pedido.

### Preparação e qualidade do dataset

- População inicial: 96.478 pedidos entregues.
- Exclusão de 22 pedidos com datas obrigatórias ausentes (aprovação ou entrega efetiva).
- Exclusão de 4 pedidos com prazo prometido negativo; prazos de zero dias foram mantidos.
- População final: **96.452 pedidos distintos**, 7 colunas e nenhum valor nulo nas colunas da view.

| Variável | Papel |
|---|---|
| `order_id` | Identificador para rastreabilidade |
| `order_approved_at` | Referência para divisão temporal |
| `prazo_prometido_dias` | Feature: dias de calendário entre aprovação e entrega estimada |
| `tempo_aprovacao_horas` | Feature: horas entre compra e aprovação |
| `quantidade_itens` | Feature: quantidade de itens por pedido |
| `quantidade_vendedores` | Feature: quantidade de vendedores distintos por pedido |
| `entregas_atrasadas` | Target binária |

A target recebe 1 quando a data efetiva de entrega supera a data estimada, considerando dias de calendário, e 0 nos demais casos elegíveis.

| Classe | Pedidos | Percentual |
|---|---:|---:|
| 0 — No prazo | 89.920 | 93,23% |
| 1 — Com atraso | 6.532 | 6,77% |
| **Total** | **96.452** | **100,00%** |

### Estratégia de modelagem

O desbalanceamento justifica priorizar o Recall da classe de atraso, acompanhado de Precision, F1-Score, PR-AUC e Accuracy. Um classificador hipotético que sempre previsse a classe 0 teria Accuracy de 93,23% na população completa, mas Recall de 0% para atrasos.

A próxima etapa prevê divisão temporal dos dados, pré-processamento ajustado exclusivamente no treino, baseline com DummyClassifier e comparação entre Logistic Regression, Decision Tree e Random Forest. Nenhum modelo foi treinado ou avaliado até o momento.

**Premissas e limitações:** as quatro features devem estar disponíveis na aprovação do pedido; essa disponibilidade é uma premissa a confirmar em uma aplicação operacional. A data efetiva de entrega é usada apenas para rotulagem e elegibilidade histórica, não como feature. O dataset não contempla cancelamentos ou pedidos não entregues. O identificador e a referência temporal não serão utilizados como features. As contagens desta etapa diferem das da EDA e do Power BI devido aos filtros adicionais de elegibilidade.

## Roadmap e entregáveis

| Fase | Entrega | Situação |
|---|---|---|
| 1. Banco e transformação | PostgreSQL, schemas, carga e modelagem relacional | Concluída |
| 2. Qualidade dos dados | Reconciliação RAW × Analytics e completude | Concluída no escopo definido |
| 3. EDA com SQL | **20 perguntas de negócio**, KPIs e insights documentados | **Concluída (20/20)** |
| 4. Python | EDA A01–A08, validação de KPIs, gráficos e síntese C01 | **Concluída no escopo definido** |
| 5. Power BI | Views `bi`, modelo dimensional, medidas DAX e três dashboards executivos | **Concluída no escopo definido** |
| 6. Machine Learning | Dataset SQL validado, treinamento e avaliação em Python | **Em andamento — preparação SQL concluída** |

As análises SQL e Python e a construção dos três dashboards Power BI foram concluídas no escopo planejado. A execução integral dos notebooks em kernel reiniciado permanece como verificação final de reprodutibilidade, se ainda não realizada.

## Organização do repositório

```text
data/
  raw/                    # CSVs locais, não versionados
  processed/              # dados derivados
sql/
  01_setup/               # estrutura do banco e tabelas
  02_profiling/           # inspeções iniciais
  03_transformation/      # camada analytics
  04_data_quality/        # reconciliação e completude
  05_eda_sql/             # consultas analíticas Q01–Q20
  06_bi_views/            # views SQL para o modelo Power BI
  07_ml_views/            # preparação e validação do dataset ML
    01_schema_ml.sql
    02_dataset_atraso_entregas.sql
    03_validacao_dataset.sql
notebooks/                # 01_exploracao_inicial.ipynb e 02_analise_exploratoria.ipynb
src/                      # módulo de conexão ao PostgreSQL
docs/                     # documentação e resultados
images/                   # diagramas e capturas dos dashboards
  dashboards/             # dashboard_vendas.png, dashboard_entregas.png, dashboard_evolucao.png
power_bi/                 # projeto Power BI (.pbip, relatório e modelo semântico)
pyproject.toml            # configuração e dependências Poetry
poetry.lock               # versões resolvidas das dependências
poetry.toml               # configuração local do ambiente Poetry
README.md
PLANO_PROJETO.md
ROADMAP_EDA_SQL.md
```

## Documentação

- [Plano geral do projeto](PLANO_PROJETO.md)
- [Roadmap e perguntas da EDA SQL](ROADMAP_EDA_SQL.md)
- [Relatório de qualidade dos dados](docs/data_quality_report.md)
- [Resultados da EDA SQL](docs/eda_sql_resultados.md)
- [Dicionário de métricas de negócio](docs/metricas_negocio.md)
- [Documentação técnica](docs/documentacao_tecnica_olist.md)
- [Roadmap da EDA Python](notebooks/roadmap_eda_python_02.md)

## Reprodução do ambiente

1. Baixar os nove CSVs no [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) e armazená-los em `data/raw/`.
2. Executar os scripts de `sql/01_setup/` conforme suas dependências.
3. Importar os CSVs para `raw` via DBeaver e validar as cargas com `sql/02_profiling/`.
4. Executar `sql/03_transformation/` na ordem definida pelos scripts.
5. Consultar `sql/04_data_quality/` e a documentação para reproduzir as validações.
6. Executar as consultas em `sql/05_eda_sql/` e conferir os resultados e as definições em `docs/`.
7. Para reproduzir a EDA Python, instalar as dependências com `poetry install`, configurar as variáveis de conexão em `.env`, manter o túnel SSH ativo e executar, em ordem, `notebooks/01_exploracao_inicial.ipynb` e `notebooks/02_analise_exploratoria.ipynb` com o kernel do Poetry.
8. Para trabalhar no Power BI, criar as views de `sql/06_bi_views/`, abrir `power_bi/olist_ecommerce.pbip`, configurar a fonte PostgreSQL local e atualizar os dados. O túnel SSH é necessário quando o banco é acessado remotamente.

9. Para reproduzir o dataset de Machine Learning, executar `sql/07_ml_views/01_schema_ml.sql`, `02_dataset_atraso_entregas.sql` e `03_validacao_dataset.sql`, nessa ordem, após a criação da camada `analytics`.

**Nota:** `.env`, `.venv/` e os CSVs locais não são versionados. A ingestão automatizada em Python e o treinamento e avaliação dos modelos de Machine Learning ainda não foram concluídos; a preparação do dataset ML em SQL foi concluída; os três dashboards Power BI foram construídos e validados no escopo definido. Arquivos locais de cache e configurações do Power BI (`.pbi/cache.abf` e `.pbi/localSettings.json`) também não são versionados. Os valores comerciais do dataset não representam receita contábil reconhecida.
