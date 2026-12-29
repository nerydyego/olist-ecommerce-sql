import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from sklearn.metrics import (
    accuracy_score,
    precision_score, 
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_curve,
    precision_recall_curve)

def calcular_metricas_classificacao(
    
    y_true: pd.Series | np.ndarray,
    y_pred: pd.Series | np.ndarray,
    y_score: pd.Series | np.ndarray
    ) -> dict[str, float]:
    """
    Calcula as principais métricas de um modelo de classificação binária.

    A função compara os rótulos reais com as classes previstas e avalia
    também a qualidade dos scores da classe positiva por meio das métricas
    ROC-AUC e Average Precision.

    Parameters
    ----------
    y_true : pd.Series or np.ndarray
        Rótulos reais das observações, representados pelas
        classes 0 e 1. Deve conter ambas as classes.

    y_pred : pd.Series or np.ndarray
        Classes previstas pelo modelo, representadas
        pelos valores 0 e 1.

    y_score : pd.Series or np.ndarray
        Probabilidades ou scores unidimensionais associados
        à classe positiva (1).

    Returns
    -------
    dict[str, float]
        Dicionário contendo as seguintes métricas:

        - Accuracy: proporção de previsões corretas.
        - Precision: proporção de positivos previstos
          que realmente são positivos.
        - Recall: proporção de positivos reais identificados.
        - F1-Score: média harmônica entre Precision e Recall.
        - ROC-AUC: capacidade discriminativa do modelo.
        - AP: Average Precision, média ponderada da Precision
          pelos incrementos de Recall.

    Notes
    -----
    A classe positiva é representada pelo valor 1.
    Métricas indefinidas por divisão por zero em Precision,
    Recall e F1-Score são representadas por zero.
    """
    accuracy = accuracy_score(
    y_true,
    y_pred,)
    
    precision = precision_score(
        y_true,
        y_pred,
        average='binary',
        pos_label=1,
        zero_division=0
    )
    
    recall = recall_score(
        y_true,
        y_pred,
        average='binary',
        pos_label=1,
        zero_division=0
    )
    f1 = f1_score(
        y_true,
        y_pred,
        average='binary',
        pos_label=1,
        zero_division=0
    )
    
    roc_auc = roc_auc_score(
        y_true,
        y_score
    )
    ap = average_precision_score(
        y_true,
        y_score,
        pos_label=1
    )
    metricas = {
        'Accuracy': accuracy,
        'Precision': precision,
        'Recall': recall,
        'F1-Score': f1,
        'ROC-AUC': roc_auc,
        'AP': ap
    }
    return metricas

def plotar_matriz_confusao(
    y_true: pd.Series | np.ndarray,
    y_pred: pd.Series | np.ndarray,
    nome_modelo: str,
    ax: Axes | None = None
) -> Axes:
    """
    Calcula e representa graficamente a matriz de confusão de um modelo
    de classificação binária.

    A matriz é construída com confusion_matrix usando as classes 0 e 1.
    Na visualização, a classe 0 é apresentada como "No Prazo" e a classe 1
    como "Atrasado", sem normalização dos valores exibidos.

    Parameters
    ----------
    y_true : pd.Series or np.ndarray
        Rótulos reais das observações, representados pelas classes 0 e 1.
        A classe 0 indica entrega no prazo e a classe 1 indica atraso.

    y_pred : pd.Series or np.ndarray
        Classes previstas pelo modelo, representadas pelos valores 0 e 1.
        Cada valor é associado ao mesmo significado de y_true.

    nome_modelo : str
        Nome do modelo utilizado no título do gráfico.

    ax : Axes or None, default=None
        Eixo do Matplotlib em que o gráfico será desenhado. Caso não seja
        informado, a função cria uma nova figura e um novo eixo.

    Returns
    -------
    Axes
        Eixo do Matplotlib contendo a matriz de confusão. A tabela apresentada
        organiza os resultados em verdadeiros negativos, falsos positivos,
        falsos negativos e verdadeiros positivos.

    Notes
    -----
    Os valores da matriz correspondem às contagens absolutas:
    a primeira linha representa a classe real 0, a segunda representa a
    classe real 1, e as colunas representam as classes previstas 0 e 1.
    As células são exibidas em escala de cores azul, com rótulo inteiro e
    sem barra de cores.
    """
    cm = confusion_matrix(
        y_true,
        y_pred,
        labels=[0,1],
        normalize=None
    )
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 5))
    
    display_cm = ConfusionMatrixDisplay(
        confusion_matrix= cm,
        display_labels=['No Prazo', 'Atrasado']
    )
    
    display_cm.plot(
        ax=ax,
        cmap='Blues',
        values_format='d',
        colorbar=False
    )
    ax.set_title(nome_modelo)
    ax.set_xlabel('Classe prevista')
    ax.set_ylabel('Classe real')
        
    return ax

def plotar_curva_roc(
    y_true: pd.Series | np.ndarray,
    y_score: pd.Series | np.ndarray,
    nome_modelo: str,
    ax: Axes | None = None,
    cor: str = 'blue',
    estilo_linha: str = '-'
    ) -> Axes:
    """
    Calcula e representa graficamente a curva ROC de um modelo de
    classificacao binaria.

    A taxa de falsos positivos (FPR) e a taxa de verdadeiros positivos
    (TPR) sao calculadas para diferentes thresholds a partir dos rótulos
    reais e dos scores da classe positiva. O valor ROC-AUC é calculado
    separadamente e usado como identificador da linha no gráfico.

    Parameters
    ----------
    y_true : pd.Series or np.ndarray
        Rótulos reais das observações, representados pelas classes 0 e 1.
        A classe positiva deve ser identificada pelo valor 1.

    y_score : pd.Series or np.ndarray
        Probabilidades ou scores unidimensionais associados à classe positiva.

    nome_modelo : str
         Nome do modelo utilizado na identificação da curva,
        acompanhado do respectivo valor da ROC-AUC.

    ax : Axes or None, default=None
        Eixo do Matplotlib em que a curva será desenhada. Caso não seja
        informado, a função cria uma nova figura e um novo eixo.

    cor : str, default='blue'
        Cor da linha utilizada para representar a curva ROC.

    estilo_linha : str, default='-'
        Estilo da linha da curva no gráfico.

    Returns
    -------
    Axes
        Eixo do Matplotlib contendo a curva ROC, os eixos FPR e TPR e uma
        grade de referência.

    Notes
    -----
    O eixo horizontal representa a taxa de falsos positivos e o eixo vertical
    representa a taxa de verdadeiros positivos. A variável threshold é
    calculada pela função roc_curve, mas não é usada diretamente no gráfico.
    """
    fpr, tpr, threshold = roc_curve( y_true, y_score, pos_label=1)
    score_roc_auc = roc_auc_score(y_true, y_score)
    if ax is None:
        fig, ax = plt.subplots(figsize=(7, 5))
    
    ax.plot(
    fpr,
    tpr,
    color= cor,
    linestyle=  estilo_linha,
    linewidth= 2,
    label= f'{nome_modelo}: (AUC = {score_roc_auc:.4f})'
    )
    ax.set_title('Curva ROC')
    ax.set_xlabel('False Positive Rate (FPR)')    
    ax.set_ylabel('True Positive Rate (TPR)') 
    ax.grid(alpha=0.3)
    
    return ax

   
def plotar_curva_precision_recall(
    y_true: pd.Series | np.ndarray,
    y_score: pd.Series | np.ndarray,
    nome_modelo: str,
    ax: Axes | None = None,
    cor: str = 'blue',
    estilo_linha: str = '-'
) -> Axes:
    """
    Calcula e representa graficamente a curva Precision-Recall de um modelo
    de classificação binária.

    A função calcula os pares Precision e Recall para diferentes thresholds
    da classe positiva e a métrica Average Precision (AP). A curva é exibida
    em formato degrau para refletir as mudanças causadas pelos thresholds.

    Parameters
    ----------
    y_true : pd.Series or np.ndarray
        Rótulos reais das observações, representados pelas classes 0 e 1.
        A classe positiva deve ser identificada pelo valor 1.

    y_score : pd.Series or np.ndarray
        Probabilidades ou scores unidimensionais associados à classe positiva.

    nome_modelo : str
        Nome do modelo exibido na legenda junto ao valor de Average Precision.

    ax : Axes or None, default=None
        Eixo do Matplotlib em que a curva será desenhada. Caso não seja
        informado, a função cria uma nova figura e um novo eixo.

    cor : str, default='blue'
        Cor da linha utilizada para representar a curva Precision-Recall.

    estilo_linha : str, default='-'
        Estilo da linha utilizada no gráfico.

    Returns
    -------
    Axes
        Eixo do Matplotlib contendo a curva Precision-Recall, títulos dos
        eixos, título do gráfico e grade de referência.

    Notes
    -----
    O eixo horizontal representa o Recall e o eixo vertical representa a
    Precision. Os thresholds calculados pela função precision_recall_curve
    determinam os pares dos eixos, mas não são exibidos diretamente.
    """
    precision, recall, threshold = precision_recall_curve(
        y_true,
        y_score,
        pos_label=1
    )
    
    score_average_precision = average_precision_score(
        y_true,
        y_score,
    )
    
    if ax is None:
        fig, ax = plt.subplots(figsize=(7, 5))
    
    ax.step(
    recall,
    precision,
    where='post',
    color=cor,
    linestyle = estilo_linha,
    linewidth= 2,
    label=f'{nome_modelo} : (AP = {score_average_precision:.4f})'
    )
    ax.set_title('Curva Precision-Recall')
    ax.set_xlabel('Recall')
    ax.set_ylabel('Precision')
    ax.grid(alpha=0.3)
    
    return ax


def plotar_comparacao_metricas(
    df_metricas: pd.DataFrame,
    ax: Axes | None = None,
    cores: list[str] | None = None,
    titulo: str = 'Comparação das Métricas'
) -> Axes:
    """
    Representa graficamente as métricas de avaliação de
    um ou mais modelos de classificação.

    Parameters
    ----------
    df_metricas : pd.DataFrame
        DataFrame contendo a coluna Modelo e as colunas
        numéricas correspondentes às métricas de avaliação.

    ax : Axes or None, default=None
        Eixo utilizado para a construção do gráfico.
        Caso não seja informado, um novo eixo será criado.

    cores : list[str] or None, default=None
        Lista de cores utilizadas para representar os modelos.
        Caso não seja informada, serão utilizadas as cores
        padrão do Matplotlib.

    titulo : str, default='Comparação das Métricas'
        Título utilizado no gráfico.

    Returns
    -------
    Axes
        Eixo contendo o gráfico comparativo das métricas.
    """
    df_grafico = df_metricas.set_index('Modelo').T
    
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 6))

    df_grafico.plot(
        kind='bar',
        color=cores,
        width=0.8,
        rot=0,
        ax=ax,
        legend=False
    )

    for container in ax.containers:
        ax.bar_label(
            container,
            fmt='%.4f',
            padding=3,
            fontsize=9
        )

    ax.set_title(titulo)
    ax.set_xlabel('Métricas de Avaliação')
    ax.set_ylabel('Score')
    ax.set_ylim(0, 1.1)
    ax.grid(axis='y', alpha=0.3)
    
    return ax
