-- ============================================================
-- Projeto: Olist Brazilian E-Commerce
-- Etapa: 07 - Machine Learning
-- Arquivo: 02_dataset_atraso_entregas.sql
-- ============================================================
--
-- Objetivo:
-- Criar uma view consolidada para treinamento de modelos de
-- Machine Learning destinados à previsão de atrasos nas entregas.
--
-- Fontes de dados:
--   analytics.orders
--   analytics.order_items
--
-- Granularidade:
--   Um registro por pedido.
--
-- Momento da previsão:
--   Aprovação do pedido.
--
-- Features preditivas:
--   prazo_prometido_dias
--   tempo_aprovacao_horas
--   quantidade_itens
--   quantidade_vendedores
--
-- Variável target:
--   entregas_atrasadas
--   0 = Entrega realizada dentro do prazo.
--   1 = Entrega realizada após a data estimada.
--
-- Critérios de elegibilidade:
--   Pedidos com status delivered.
--   Datas de aprovação, entrega estimada e entrega real não nulas.
--   Prazo prometido maior ou igual a zero.
--
-- Premissas e limitações:
--   As features devem estar disponíveis na aprovação do pedido.
--   A data real de entrega é utilizada exclusivamente na target
--   e nos critérios de elegibilidade do dataset histórico.
--   O modelo não contempla pedidos cancelados ou não entregues.
--
-- Resultado esperado:
--   96.452 registros e 7 colunas.
--
-- View: ml.vw_dataset_atraso_entregas
-- ============================================================

create or replace view ml.vw_dataset_atraso_entregas as 
with itens_por_pedido as (
		select 
			oi.order_id,
			count(*) as quantidade_itens,
			count(distinct oi.seller_id) as quantidade_vendedores
		from analytics.order_items oi
		group by oi.order_id)
select 
	o.order_id,
	o.order_approved_at,
	(o.order_estimated_delivery_date::date - o.order_approved_at::date) as prazo_prometido_dias,
	extract( epoch from (o.order_approved_at - o.order_purchase_timestamp)) / 3600 as tempo_aprovacao_horas,
	ipp.quantidade_itens,
	ipp.quantidade_vendedores,
	case 
		when o.order_estimated_delivery_date::date >= o.order_delivered_customer_date::date then 0
		else 1
	end as entregas_atrasadas,
	o.order_delivered_customer_date
from analytics.orders o
left join itens_por_pedido ipp
on o.order_id = ipp.order_id
where o.order_status = 'delivered'
	and (order_approved_at is not null 
	and order_estimated_delivery_date is not null 
	and order_delivered_customer_date is not null)
	and (o.order_estimated_delivery_date::date - o.order_approved_at::date) >= 0
	and (o.order_approved_at) < (o.order_delivered_customer_date);


select count(*) from ml.vw_dataset_atraso_entregas vdae 
select * from ml.vw_dataset_atraso_entregas

select 
		count(distinct order_id)
from ml.vw_dataset_atraso_entregas vdae 

	select 
		column_name,
		data_type, 
		is_nullable
	from information_schema."columns" c 
	where table_schema = 'ml'
	and c.table_name = 'vw_dataset_atraso_entregas'
	order by ordinal_position;


	
	
	
