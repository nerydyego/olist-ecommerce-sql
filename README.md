# Olist E-Commerce | SQL, Analytics e Ciência de Dados

Projeto de portfólio de **engenharia, análise e ciência de dados** com o [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). O objetivo é transformar dados transacionais em indicadores de negócio, evoluindo de **PostgreSQL e SQL** para **Python, Power BI e Machine Learning**.

**Status:** banco de dados, qualidade dos dados, **EDA SQL (20/20)**, **EDA Python (A01–A08 e C01)** e **Power BI (três dashboards)** concluídos no escopo definido. **Machine Learning em andamento:** ambiente Python configurado, dataset SQL corrigido e validado, análise e preparação das features, separação temporal e pré-processamento concluídos. Baseline e Regressão Logística concluídos no escopo inicial, com módulos reutilizáveis de preparação e avaliação. Etapa 06 em andamento (5 de 8 etapas concluídas).

## Tecnologias

- **Utilizadas:** PostgreSQL 16, SQL, DBeaver, Docker, Ubuntu Server, Python 3.12, Poetry, pandas, SQLAlchemy, Matplotlib, seaborn, NumPy, Jupyter, Power BI (Power Query, DAX e PBIP), Git e GitHub.
- **Machine Learning:** scikit-learn utilizado no treinamento e avaliação do baseline e da Regressão Logística; joblib disponível para persistência futura dos modelos.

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
         `--> Machine Learning / dataset validado, separação temporal, pipelines, baseline e Regressão Logística concluídos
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
- **Preparação ML em SQL e Python concluída:** 96.394 pedidos distintos, quatro features numéricas e target binária; 6.532 pedidos atrasados (6,78%). Auditoria temporal, análise de outliers, seleção de features e validação de X e y concluídas.
- **Separação temporal e pré-processamento ML:** 75.388 pedidos de treino, 18.610 de teste e 2.396 temporariamente inelegíveis; sete funções reutilizáveis implementadas em `src/ml/preprocessing.py`, com integração das funções de preparação e do pipeline Dummy realizada no baseline.
- **Baseline ML concluído:** duas estratégias DummyClassifier avaliadas; Accuracy de 96,40% com Recall zero na estratégia Prior e Recall de 100% com Precision de 3,60% na estratégia Constant. Cinco funções de avaliação implementadas e revisadas estaticamente.
- **Regressão Logística concluída no escopo inicial:** ROC-AUC de 0,6848 e AP de 0,0632, superiores ao baseline; Recall zero no threshold padrão. Coeficientes e Odds Ratios interpretados; quatro funções de avaliação reutilizadas com sucesso.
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

**Como adicionar as imagens:** crie `images/` caso a pasta ainda não exista; exporte ou capture cada página do Power BI em PNG; salve os três arquivos com os nomes indicados acima. Os links Markdown já estão preparados e passarão a renderizar as capturas no GitHub após o commit dos arquivos. Enquanto os PNGs não forem adicionados, o GitHub exibirá referências de imagem não encontradas.

## Machine Learning — Previsão de atrasos nas entregas

**Objetivo:** classificação binária do risco de atraso no momento da aprovação do pedido, utilizando dados históricos de pedidos entregues.

A view `ml.vw_dataset_atraso_entregas`, construída a partir de `analytics.orders` e `analytics.order_items`, consolida um registro por pedido.

### Preparação e qualidade do dataset

- População inicial: 96.478 pedidos entregues.
- Exclusão de 22 pedidos com datas obrigatórias ausentes (aprovação ou entrega efetiva).
- Exclusão inicial de 4 pedidos com prazo prometido negativo, resultando em 96.452 registros.
- Auditoria temporal: 61 pedidos na origem apresentavam aprovação no mesmo instante ou após a entrega efetiva; 58 estavam presentes na view inicial.
- Correção da view com a condição `order_approved_at < order_delivered_customer_date`, comparando timestamps completos. Os 58 registros excluídos pertenciam à classe 0.
- População final: **96.394 pedidos distintos**, 8 colunas, nenhum valor nulo e nenhum identificador duplicado. Não restaram violações da nova regra temporal.

| Variável | Papel |
|---|---|
| `order_id` | Identificador para rastreabilidade |
| `order_approved_at` | Referência para divisão temporal |
| `prazo_prometido_dias` | Feature: dias de calendário entre aprovação e entrega estimada |
| `tempo_aprovacao_horas` | Feature: horas entre compra e aprovação |
| `quantidade_itens` | Feature: quantidade de itens por pedido |
| `quantidade_vendedores` | Feature: quantidade de vendedores distintos por pedido |
| `entregas_atrasadas` | Target binária |
| `order_delivered_customer_date` | Controle auxiliar da disponibilidade histórica dos rótulos; não é feature |

A target recebe 1 quando a data efetiva de entrega supera a data estimada, considerando dias de calendário, e 0 nos demais casos elegíveis.

| Classe | Pedidos | Percentual |
|---|---:|---:|
| 0 — No prazo | 89.862 | 93,22% |
| 1 — Com atraso | 6.532 | 6,78% |
| **Total** | **96.394** | **100,00%** |

### Análise e preparação das features

A preparação em Python está documentada em [`03_ml_preparacao_dados.ipynb`](notebooks/03_ml_preparacao_dados.ipynb). Foram realizadas análises descritivas, histogramas, boxplots, identificação de valores extremos pelo IQR e verificações de consistência com as regras de negócio.

| Feature | Mediana | Mínimo | Máximo | Outliers pelo IQR |
|---|---:|---:|---:|---:|
| Prazo prometido (dias) | 23 | 1 | 154 | 1.769 (1,84%) |
| Tempo de aprovação (horas) | 0,3431 | 0 | 741,4436 | 8.953 (9,29%) |
| Quantidade de itens | 1 | 1 | 21 | 9.628 (9,99%) |
| Quantidade de vendedores | 1 | 1 | 5 | 1.273 (1,32%) |

Os valores extremos foram preservados por ausência de evidências suficientes para exclusão. As contagens são individuais por feature e podem se sobrepor. Não foram aplicadas imputação, winsorização, transformação logarítmica ou reamostragem.

| Estrutura | Tipo | Dimensão |
|---|---|---|
| `df` | DataFrame | (96394, 8) |
| `X` | DataFrame | (96394, 4) |
| `y` | Series | (96394,) |
| `dados_auxiliares` | DataFrame | (96394, 3) |

Foram validados os tipos, dimensões, unicidade e alinhamento dos índices, igualdade dos conteúdos com as seleções originais, ausência de nulos e preservação da distribuição do target.

### Separação temporal e persistência do dataset

A view foi ampliada com `order_delivered_customer_date`, preservando os 96.394 pedidos, a distribuição do target e a ausência de nulos e duplicidades de identificadores. A data efetiva de entrega permite controlar a disponibilidade histórica dos rótulos sem utilizá-la como feature.

A distribuição temporal foi analisada por ano e mês de aprovação, incluindo contagens acumuladas e cenários de corte. A data selecionada foi **01/06/2018 às 00:00:00**, próxima da proporção desejada de 80% de treino e 20% de teste.

| Data de corte candidata | Treino potencial | Teste potencial |
|---|---:|---:|
| 01/05/2018 | 70.844 (73,49%) | 25.550 (26,51%) |
| 01/06/2018 | 77.784 (80,69%) | 18.610 (19,31%) |
| 01/07/2018 | 83.878 (87,02%) | 12.516 (12,98%) |
| 01/08/2018 | 89.899 (93,26%) | 6.495 (6,74%) |

Para evitar vazamento temporal de rótulos, adotou-se uma regra conservadora: a entrega efetiva deve ter ocorrido antes do corte para que um pedido aprovado antes dele seja elegível ao treinamento, assumindo disponibilidade do registro nessa data.

| Grupo | Regra temporal | Pedidos |
|---|---|---:|
| Treino elegível | Aprovação e entrega anteriores ao corte | 75.388 |
| Temporariamente inelegíveis | Aprovação anterior e entrega no corte ou posterior | 2.396 |
| Teste | Aprovação no corte ou posterior | 18.610 |
| **Total** | | **96.394** |

A população efetiva de modelagem é de **93.998 pedidos**, com 80,20% para treino e 19,80% para teste. Os 2.396 pedidos temporariamente inelegíveis (2,49% do dataset original) não são registros inválidos e permanecem na base completa. A regra pode favorecer entregas mais rápidas próximas ao corte. Os demais cenários foram comparados apenas por volume potencial; não se afirma que o corte escolhido seja ótimo.

O dataset completo foi ordenado por `order_approved_at` e `order_id`, com dimensões preservadas e monotonicidade temporal validada, e exportado para `data/processed/dataset_atraso_entregas.csv` (UTF-8, separador vírgula, sem índice). A existência do arquivo foi confirmada. O CSV contém as oito colunas, sem padronização ou balanceamento, e foi selecionado para versionamento no Git, como exceção aos dados brutos. O PostgreSQL permanece como fonte oficial.

O notebook 03 encerra a preparação e persistência. No [`04_ml_separacao_dados.ipynb`](notebooks/04_ml_separacao_dados.ipynb), foram concluídas a leitura do CSV, a separação temporal e as verificações de reconciliação, ausência de sobreposição e alinhamento entre features e target.

| Conjunto | Classe 0 — No prazo | Classe 1 — Atraso | Total |
|---|---:|---:|---:|
| Treino | 70.020 (92,88%) | 5.368 (7,12%) | 75.388 |
| Teste | 17.940 (96,40%) | 670 (3,60%) | 18.610 |

As matrizes `X_train` e `X_test` possuem quatro features e dimensões (75388, 4) e (18610, 4), respectivamente. Os vetores `y_train` e `y_test` possuem 75.388 e 18.610 elementos. A diferença na prevalência de atrasos entre os conjuntos é descritiva e não demonstra causalidade nem orienta ajustes com base no teste.

### Estratégia de modelagem

O desbalanceamento justifica priorizar o Recall da classe de atraso, acompanhado de Precision, F1-Score, Average Precision (AP), ROC-AUC e Accuracy. Um classificador hipotético que sempre previsse a classe 0 teria Accuracy de 93,22% na população completa, mas Recall de 0% para atrasos.

As análises exploratórias de correlação e multicolinearidade (Pearson, Spearman, ponto-bisserial e VIF) foram realizadas na preparação do dataset. Optou-se por não repeti-las no notebook 04, mantendo as quatro features sem seleção ou ajuste de modelos baseado na análise da base completa. Se necessária para decisões futuras, a investigação será realizada apenas no treino.

O `StandardScaler` foi ajustado exclusivamente no treino e aplicado ao teste sem novo ajuste. A verificação didática confirmou médias próximas de zero e desvios-padrão unitários no treino. Os arrays padronizados dessa demonstração não serão utilizados diretamente no treinamento: os pipelines receberão as features em escala original.

| Classificador | Pré-processamento |
|---|---|
| DummyClassifier | `passthrough` |
| LogisticRegression | `StandardScaler()` |
| DecisionTreeClassifier | `passthrough` |
| RandomForestClassifier | `passthrough` |

O ajuste de transformações ocorrerá somente no treino (ou na partição de treino de cada validação). Não foi aplicado balanceamento das classes.

O baseline e a Regressão Logística foram treinados e avaliados. A Árvore de Decisão e o Random Forest serão desenvolvidos na sequência. A Regressão Logística apresentou capacidade discriminativa superior ao baseline, mas não identificou atrasos no threshold padrão.

**Premissas e limitações:** as quatro features devem estar disponíveis na aprovação do pedido; essa disponibilidade é uma premissa a confirmar em uma aplicação operacional. A data efetiva de entrega é usada apenas para rotulagem e elegibilidade histórica, não como feature. O dataset não contempla cancelamentos ou pedidos não entregues. O identificador e a referência temporal não serão utilizados como features. As contagens desta etapa diferem das da EDA e do Power BI devido aos filtros adicionais de elegibilidade. A disponibilidade histórica dos rótulos foi controlada pela data efetiva de entrega, utilizada como aproximação conservadora da disponibilidade do registro.

### Baseline — DummyClassifier

O notebook [`05_ml_baseline.ipynb`](notebooks/05_ml_baseline.ipynb) estabelece referências de desempenho sem aprendizado de relações entre as features e o target. Foram ajustadas duas estratégias no treino elegível (75.388 pedidos) e avaliadas no teste temporal (18.610 pedidos): `prior`, que prevê sempre a classe majoritária, e `constant`, configurada para prever sempre a classe 1.

| Modelo | Accuracy | Precision | Recall | F1-Score | ROC-AUC | AP |
|---|---:|---:|---:|---:|---:|---:|
| Dummy — Prior | 0,9640 | 0,0000 | 0,0000 | 0,0000 | 0,5000 | 0,0360 |
| Dummy — Constant (1) | 0,0360 | 0,0360 | 1,0000 | 0,0695 | 0,5000 | 0,0360 |

| Modelo | TN | FP | FN | TP |
|---|---:|---:|---:|---:|
| Dummy — Prior | 17.940 | 0 | 670 | 0 |
| Dummy — Constant (1) | 0 | 17.940 | 0 | 670 |

O modelo Prior apresenta alta Accuracy, mas não identifica nenhum atraso (Precision indefinida, representada por zero com `zero_division=0`). O modelo Constant identifica todos os atrasos, ao custo de 17.940 falsos positivos. Ambos apresentam ROC-AUC de 0,5 e AP igual à prevalência de atrasos no teste (3,60%), sem capacidade de discriminação. AP é a Average Precision, não a área trapezoidal sob a curva Precision-Recall.

Foram construídas matrizes de confusão, curvas ROC e Precision-Recall e gráficos comparativos das métricas. Os resultados constituem referências, não critérios rígidos de aprovação nem modelos para uso operacional. A próxima etapa buscará identificar atrasos com Recall elevado, controlando falsos positivos e considerando Precision, F1-Score, AP e ROC-AUC. A seleção de hiperparâmetros e thresholds deverá ocorrer em validação temporal dentro do treino, sem ajustes orientados pelos resultados do teste.

### Regressão Logística — LogisticRegression

O notebook [`06_ml_logistic_regression.ipynb`](notebooks/06_ml_logistic_regression.ipynb) documenta o treinamento inicial com `StandardScaler` e `LogisticRegression` integrados em um pipeline. Foram utilizadas as quatro features definidas anteriormente, os 75.388 pedidos elegíveis de treino e os 18.610 pedidos do teste temporal.

**Configuração inicial:** solver `lbfgs`, regularização L2 (`l1_ratio=0.0`), `C=1.0`, `max_iter=100`, `tol=0.0001`, `class_weight=None` e threshold padrão de 0,5. O treinamento terminou após nove iterações, sem aviso de convergência no output apresentado. Não houve reamostragem ou otimização de hiperparâmetros.

| Modelo | Accuracy | Precision | Recall | F1-Score | ROC-AUC | AP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dummy — Prior | 0,9640 | 0,0000 | 0,0000 | 0,0000 | 0,5000 | 0,0360 |
| Dummy — Constant (1) | 0,0360 | 0,0360 | 1,0000 | 0,0695 | 0,5000 | 0,0360 |
| Logistic Regression | 0,9640 | 0,0000 | 0,0000 | 0,0000 | 0,6848 | 0,0632 |

A matriz de confusão apresentou 17.940 verdadeiros negativos, zero falsos positivos, 670 falsos negativos e zero verdadeiros positivos. A Precision indefinida foi representada por zero. Embora a ROC-AUC e a AP indiquem discriminação superior ao baseline, o modelo não atende ao objetivo de identificar atrasos na configuração inicial. Foram geradas a matriz de confusão e as curvas ROC e Precision-Recall com as funções reutilizáveis de avaliação.

#### Coeficientes e Odds Ratios

| Feature | Coeficiente | Odds Ratio | Variação das odds |
|---|---:|---:|---:|
| `prazo_prometido_dias` | -0,052077 | 0,949256 | -5,07% |
| `tempo_aprovacao_horas` | 0,091596 | 1,095922 | +9,59% |
| `quantidade_itens` | -0,045987 | 0,955055 | -4,49% |
| `quantidade_vendedores` | -0,192292 | 0,825066 | -17,49% |

Os Odds Ratios foram calculados por vetorização com NumPy (`exp(coeficiente)`); a variação percentual corresponde a `(Odds Ratio - 1) × 100`. Os valores representam associações condicionais ao aumento de um desvio-padrão da feature, mantendo as demais constantes, e não variações diretas de probabilidade ou relações causais. A baixa variabilidade da quantidade de vendedores exige cautela na interpretação operacional.

**Próximos passos:** treinamento inicial da Árvore de Decisão e do Random Forest. A validação temporal interna, ponderação de classes e otimização de hiperparâmetros e threshold ficam reservadas à etapa 07. Os resultados já observados no teste são referências exploratórias, não devem orientar ajustes ou seleção de modelos. Caso influenciem essas decisões, será necessário um conjunto independente para avaliação final.

### Modularização e reutilização

O módulo [`src/ml/preprocessing.py`](src/ml/preprocessing.py) centraliza o caminho do CSV, a data de corte, as features, o target e as colunas auxiliares e temporais.

| Função | Responsabilidade |
|---|---|
| `carregar_dataset()` | Leitura do CSV e interpretação das datas |
| `separar_dados_temporalmente()` | Construção de treino, teste e inelegíveis |
| `separar_features_target()` | Seleção de X e y |
| `criar_pipeline_dummy()` | Pipeline baseline |
| `criar_pipeline_lr()` | Pipeline de Regressão Logística |
| `criar_pipeline_dt()` | Pipeline de Árvore de Decisão |
| `criar_pipeline_rf()` | Pipeline de Random Forest |

As quatro funções fábrica criam novas instâncias dos pipelines sem treinamento. A integração das funções de carregamento, separação temporal, seleção de features e criação do pipeline Dummy foi realizada no notebook 05. A fábrica da Regressão Logística também foi utilizada com sucesso no notebook 06; as fábricas de Árvore de Decisão e Random Forest serão utilizadas nos respectivos notebooks.

O módulo [`src/ml/evaluation.py`](src/ml/evaluation.py) centraliza cinco funções de avaliação:

| Função | Responsabilidade |
|---|---|
| `calcular_metricas_classificacao()` | Accuracy, Precision, Recall, F1-Score, ROC-AUC e AP |
| `plotar_matriz_confusao()` | Matriz de confusão em contagens absolutas |
| `plotar_curva_roc()` | Curva ROC e ROC-AUC |
| `plotar_curva_precision_recall()` | Curva Precision-Recall e AP |
| `plotar_comparacao_metricas()` | Comparação gráfica das métricas |

Os dois módulos totalizam 12 funções reutilizáveis. As funções de avaliação foram revisadas estaticamente. No notebook 06, foram executadas com sucesso as funções de cálculo de métricas, matriz de confusão, curva ROC e curva Precision-Recall. A função de comparação gráfica permanece pendente de validação em execução. As funções gráficas retornam objetos `Axes`, deixando a exibição e as linhas de referência sob responsabilidade do notebook.

### Roadmap de Machine Learning

| Etapa | Situação |
|---|---|
| 01. Configuração do ambiente | Concluída |
| 02. Importação e validação do dataset | Concluída |
| 03. Análise e preparação das features | Concluída |
| 04. Separação temporal e pré-processamento | Concluída no escopo definido |
| 05. Modelo baseline | Concluída no escopo definido |
| 06. Treinamento dos modelos | Em andamento — Regressão Logística concluída; Árvore de Decisão e Random Forest pendentes |
| 07. Avaliação e otimização | Pendente |
| 08. Documentação e exportação | Pendente |

**Progresso:** 5 de 8 etapas concluídas (62,5% por contagem de etapas, não por esforço); etapa 06 em andamento, com 1 de 3 modelos supervisionados concluído no escopo inicial. Próximo notebook: Árvore de Decisão.

## Roadmap e entregáveis

| Fase | Entrega | Situação |
|---|---|---|
| 1. Banco e transformação | PostgreSQL, schemas, carga e modelagem relacional | Concluída |
| 2. Qualidade dos dados | Reconciliação RAW × Analytics e completude | Concluída no escopo definido |
| 3. EDA com SQL | **20 perguntas de negócio**, KPIs e insights documentados | **Concluída (20/20)** |
| 4. Python | EDA A01–A08, validação de KPIs, gráficos e síntese C01 | **Concluída no escopo definido** |
| 5. Power BI | Views `bi`, modelo dimensional, medidas DAX e três dashboards executivos | **Concluída no escopo definido** |
| 6. Machine Learning | Dataset SQL validado, preparação das features, treinamento e avaliação em Python | **Em andamento — etapas 01–05 concluídas; Regressão Logística concluída; Árvore de Decisão a iniciar** |

As análises SQL e Python e a construção dos três dashboards Power BI foram concluídas no escopo planejado. A execução integral dos notebooks em kernel reiniciado permanece como verificação final de reprodutibilidade, se ainda não realizada.

## Organização do repositório

```text
data/
  raw/                    # CSVs locais, não versionados
  processed/              # dados derivados; CSV ML selecionado para versionamento
    dataset_atraso_entregas.csv  # gerado pelo notebook 03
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
notebooks/
  01_exploracao_inicial.ipynb
  02_analise_exploratoria.ipynb
  03_ml_preparacao_dados.ipynb
  04_ml_separacao_dados.ipynb
  05_ml_baseline.ipynb          # baseline concluído
  06_ml_logistic_regression.ipynb # treinamento inicial concluído
  07_ml_decision_tree.ipynb
  08_ml_random_forest.ipynb
  09_ml_comparacao_modelos.ipynb
src/
  database.py             # conexão ao PostgreSQL
  ml/
    __init__.py
    preprocessing.py      # configurações, separação e funções fábrica de pipelines
    evaluation.py         # métricas e visualizações reutilizáveis
models/                   # artefatos de modelos locais, não versionados
docs/                     # documentação e resultados
images/                   # diagramas e capturas dos dashboards
  financeiro.png          # caminho previsto para a captura de Vendas
  entregas.png            # caminho previsto para a captura de Entregas
  evolucao.png            # caminho previsto para a captura de Evolução
power_bi/                 # projeto Power BI (.pbip, relatório e modelo semântico)
pyproject.toml            # configuração e dependências Poetry
poetry.lock               # versões resolvidas das dependências
poetry.toml               # configuração local do ambiente Poetry
README.md
PLANO_PROJETO.md
ROADMAP_EDA_SQL.md
```

Os notebooks 03 e 04 documentam a preparação e separação dos dados; os notebooks 05–09 são destinados à modelagem e comparação dos classificadores.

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

10. Com o ambiente Poetry e a conexão PostgreSQL configurados, executar `notebooks/03_ml_preparacao_dados.ipynb` para reproduzir a importação, análise, validação das features, definição do corte e exportação do CSV. Após gerar o arquivo local, as etapas de separação e modelagem poderão utilizar o CSV sem conexão recorrente ao PostgreSQL. Na leitura, interpretar explicitamente as duas colunas temporais como datetime. 

11. Executar `notebooks/04_ml_separacao_dados.ipynb` para reproduzir a separação temporal e a demonstração do pré-processamento. O módulo `src/ml/preprocessing.py` centraliza as funções reutilizáveis.

12. Executar `notebooks/05_ml_baseline.ipynb` para reproduzir o treinamento e a avaliação das duas estratégias DummyClassifier. 

13. Executar `notebooks/06_ml_logistic_regression.ipynb` para reproduzir o treinamento inicial, as previsões, métricas, visualizações e Odds Ratios. Os notebooks 07–09 permanecem pendentes.

**Nota:** `.env`, `.venv/` e os CSVs brutos não são versionados. O CSV processado de ML foi selecionado como exceção para facilitar a reprodução dos experimentos. A ingestão automatizada em Python e o treinamento e avaliação dos modelos supervisionados ainda não foram concluídos; a preparação do dataset, a separação temporal, o pré-processamento, o baseline e a Regressão Logística inicial foram concluídos; quatro das cinco funções de avaliação foram utilizadas com sucesso no notebook 06; os três dashboards Power BI foram construídos e validados no escopo definido. Arquivos locais de cache e configurações do Power BI (`.pbi/cache.abf` e `.pbi/localSettings.json`) também não são versionados. Os valores comerciais do dataset não representam receita contábil reconhecida.
