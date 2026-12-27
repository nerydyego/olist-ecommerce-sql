import pandas as pd
from pathlib import Path


# ==========================================
# CONFIGURAÇÕES DO PROJETO
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]
DATASET_PATH = BASE_DIR / 'data' / 'processed' / 'dataset_atraso_entregas.csv'
DATA_CORTE = pd.Timestamp('2018-06-01 00:00:00')
FEATURES = ['prazo_prometido_dias',
            'tempo_aprovacao_horas',
            'quantidade_itens',
            'quantidade_vendedores']
TARGET = 'entregas_atrasadas'
VARIAVEIS_AUXILIARES = ['order_id','order_approved_at', 'order_delivered_customer_date']
COLUNAS_DATETIME = ['order_approved_at', 'order_delivered_customer_date']

# ==========================================
# CARREGAMENTO DO DATASET
# ==========================================

def carregar_dataset()-> pd.DataFrame:
    '''
    Carrega o dataset processado e interpreta as colunas temporais.

    Returns
    -------
    pd.DataFrame
        Dataset de entregas com as colunas temporais
        interpretadas como datetime.
    '''
    df = pd.read_csv(
        DATASET_PATH,
        encoding='utf-8',
        parse_dates=COLUNAS_DATETIME)
    return df

# ==========================================
# SEPARAÇÃO TEMPORAL DOS DADOS
# ==========================================

def separar_dados_temporalmente(
    df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]: 
    """
    Separa o dataset em conjuntos de treinamento, teste e
    registros inelegíveis, respeitando a data de corte e a
    disponibilidade temporal dos resultados das entregas.

    Parameters
    ----------
    df : pd.DataFrame
        Dataset processado contendo as informações dos pedidos
        e suas respectivas datas de aprovação e entrega.

    Returns
    -------
    df_train : pd.DataFrame
        Conjunto de treinamento temporalmente elegível.
    df_test : pd.DataFrame
        Conjunto de teste.
    df_inelegiveis : pd.DataFrame
        Pedidos aprovados antes da data de corte, mas entregues
        na data de corte ou posteriormente.
    """
    # 1. Construção a máscara de treinamento.
    mascara_treino = (df['order_approved_at'] < DATA_CORTE) & (df['order_delivered_customer_date'] < DATA_CORTE)
    # 2. Construção a máscara de registros inelegíveis.
    mascara_inelegivel = (df['order_approved_at'] < DATA_CORTE) & (df['order_delivered_customer_date'] >= DATA_CORTE)
    # 3. Construção a máscara de teste.
    mascara_teste = df['order_approved_at'] >= DATA_CORTE
    # 4. Construção os três DataFrames utilizando loc e copy().
    df_train = df.loc[mascara_treino].copy()
    df_test = df.loc[mascara_teste].copy()
    df_inelegiveis = df.loc[mascara_inelegivel].copy()
    # 5. Retornar os três DataFrames.
    return df_train, df_test, df_inelegiveis

# ==========================================
# SEPARAÇÃO DAS FEATURES E TARGET
# ==========================================

def separar_features_target(
    df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.Series]:
    """
    Separa as variáveis independentes (features) da variável
    dependente (target) de um conjunto de dados.

    Parameters
    ----------
    df : pd.DataFrame
        Conjunto de dados contendo as features e o target
        definidos nas constantes do módulo.

    Returns
    -------
    X : pd.DataFrame
        Matriz contendo as features selecionadas.
    y : pd.Series
        Vetor contendo a variável alvo.
    """

    # 1. Seleciona as features utilizando FEATURES.
    X = df[FEATURES]
    # 2. Seleciona o target utilizando TARGET.
    y = df[TARGET]
    # 3. Retornar os objetos X e y.
    return X, y

# ==========================================
# CONSTRUÇÃO DOS PIPELINES
# ==========================================

from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


def criar_pipeline_dummy() -> Pipeline:
    """
    Cria um pipeline de DummyClassifier sem padronização.

    Returns
    -------
    Pipeline
        Nova instância do pipeline de DummyClassifier.
    """
    pipeline_dummy = Pipeline(
        steps=[
            ('preprocessamento', 'passthrough'),
            ('modelo', DummyClassifier())
        ]
    )
    return pipeline_dummy

def criar_pipeline_lr() -> Pipeline:
    """
    Cria um pipeline de LogisticRegression com padronização StandardScaler.

    Returns
    -------
    Pipeline
        Nova instância do pipeline de LogisticRegression.
    """
    pipeline_lr = Pipeline(
        steps=[
            ('preprocessamento', StandardScaler()),
            ('modelo', LogisticRegression())
        ]
    )
    return pipeline_lr

def criar_pipeline_dt() -> Pipeline:
    """
    Cria um pipeline de DecisionTreeClassifier sem padronização.
    
    Returns
    -------
    Pipeline
        Nova instância do pipeline de DecisionTreeClassifier.
    """
    pipeline_dt = Pipeline(
        steps=[
            ('preprocessamento', 'passthrough'),
            ('modelo', DecisionTreeClassifier())
        ]
    )
    return pipeline_dt

def criar_pipeline_rf() -> Pipeline:
    """
    Cria um pipeline de RandomForestClassifier sem padronização.
        
    Returns
    -------
    Pipeline
        Nova instância do pipeline de RandomForestClassifier.
    """
    pipeline_rf = Pipeline(
        steps=[
            ('preprocessamento', 'passthrough'),
            ('modelo', RandomForestClassifier())
        ]   
    )
    return pipeline_rf