-- ============================================================
-- Projeto: Olist Brazilian E-Commerce
-- Etapa: 07 - Machine Learning
-- Arquivo: 03_validacao_dataset.sql
-- ============================================================
--
-- Objetivo:
-- Realizar a auditoria final do dataset de Machine Learning
-- antes de sua utilização no ambiente Python.
--
-- Fonte:
--   ml.vw_dataset_atraso_entregas
--
-- Validações:
--   01 - Integridade, granularidade e valores nulos.
--   02 - Distribuição da variável target e desbalanceamento.
--
-- Resultado esperado:
--   96.452 registros.
--   Um registro por pedido.
--   Ausência de valores nulos.
--   Target binária composta pelas classes 0 e 1.
-- ============================================================

select
	count(*) total_de_registros,
	count(distinct vdae.order_id) pedidos_distintos,
	count(*) - count(vdae.order_id) nulos_order_id,
	count(*) - count(vdae.order_approved_at) nulos_order_approved_at,
	count(*) - count(vdae.prazo_prometido_dias) nulos_prazo_prometido_dias,
	count(*) - count(vdae.tempo_aprovacao_horas) nulos_tempo_aprovacao_horas,
	count(*) - count(vdae.quantidade_itens ) nulos_quantidade_itens,
	count(*) - count(vdae.quantidade_vendedores) nulos_quantidade_vendedores,
	count(*) - count(vdae.entregas_atrasadas) nulos_entregas_atrasadas,
	count(*) - count(vdae.order_delivered_customer_date) nulos_entrega_cliente
FROM ml.vw_dataset_atraso_entregas vdae ; 

-- ============================================================
-- 01 - Validação de integridade e granularidade
-- ============================================================
-- Verificar a quantidade total de registros, a unicidade
-- dos pedidos e a presença de valores nulos em todas as
-- colunas do dataset consolidado de Machine Learning.

select * from ml.vw_dataset_atraso_entregas vdae;

-- ============================================================
-- 02 - Distribuição da variável target
-- ============================================================
-- Identificar a frequência absoluta e relativa das classes
-- da variável entregas_atrasadas, permitindo avaliar o
-- desbalanceamento do dataset antes do treinamento dos modelos
-- de Machine Learning.
--
-- Classe 0: entrega dentro do prazo.
-- Classe 1: entrega com atraso.


select 
	entregas_atrasadas,
	count(*) as quantidade,
	round((count(vdae.entregas_atrasadas) / sum(count(*)) over()) * 100, 2) as percentual
from ml.vw_dataset_atraso_entregas vdae 
group by entregas_atrasadas;



--  consistência cronológica
-- Identificar pedidos cuja aprovação tenha ocorrido em um momento igual ou posterior à entrega efetiva.

select 
	count(*)
from ml.vw_dataset_atraso_entregas vdae 
where (vdae.order_approved_at) >= (vdae.order_delivered_customer_date) 

--
select 
	vdae.entregas_atrasadas, 
	count(*) as quantidade,
	round(count(*) * 100 / sum(count(*)) over(),2) as percentual  	 	
from ml.vw_dataset_atraso_entregas vdae
group by vdae.entregas_atrasadas 
order by entregas_atrasadas ASC;


