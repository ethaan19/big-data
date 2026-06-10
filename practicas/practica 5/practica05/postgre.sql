/*
Ejercicio 1: Productos con Stock Bajo
Crear una consulta usando CTE que:
Calcule el stock promedio de todos los productos
Muestre los productos con stock inferior al 50% del promedio
Incluya: nombre del producto, categoría, stock actual, stock promedio y el porcentaje que representa del
promedio
Pista: Usa CROSS JOIN para combinar el CTE del promedio con la tabla de productos.
*/
with stock_promedio as (
	select avg(stock) as promedio from productos
)
select productos.nombre as producto,
categorias.nombre as categoria,
productos.stock,
(productos.stock / stock_promedio.promedio) * 100 as porcentaje_del_promedio
from productos join categorias on productos.categoria_id = categorias.categoria_id
cross join stock_promedio where productos.stock < stock_promedio.promedio * 0.5

/*
Ejercicio 2: Análisis de Pedidos por Estado y País
Crear una consulta con múltiples CTEs que:
Primero agrupe los pedidos por estado y país del cliente
Luego calcule el porcentaje que representa cada combinación estado-país del total
Muestre: país, estado del pedido, cantidad de pedidos, total facturado y porcentaje del total
Pista: Necesitarás un CTE para los totales por estado/país y otro para el gran total.
*/
with pedidos_agrupados as (
	select pedidos.estado, clientes.pais, count(pedidos.pedido_id) as cantidad_pedidos, sum(pedidos.total) as total_facturado
	from pedidos join clientes on pedidos.cliente_id = clientes.cliente_id
	group by clientes.pais, pedidos.estado
),
total as (
	select sum(total) as total_general from pedidos
)
select pedidos_agrupados.estado, pedidos_agrupados.pais, pedidos_agrupados.cantidad_pedidos,
pedidos_agrupados.cantidad_pedidos,
(pedidos_agrupados.total_facturado / total.total_general) * 100 as porcentaje_del_total
from pedidos_agrupados
cross join total
order by pedidos_agrupados.estado, pedidos_agrupados.pais

/*
Ejercicio 3: Productos Más Vendidos por Categoría
Crear una consulta usando CTEs que:
Identifique el producto más vendido (por unidades) de cada categoría
Muestre: nombre de categoría, nombre del producto, unidades vendidas, ingresos generados
Solo incluya productos que hayan tenido al menos una venta
Pista: Usa RANK() o ROW_NUMBER() dentro de un CTE con PARTITION BY.
*/
with ventas_por_producto as (
	select productos.nombre as producto,
	categorias.nombre as categoria,
	sum(detalle_pedidos.cantidad) as unidades_vendidas,
	sum(detalle_pedidos.subtotal) as ingresos_generados
	from productos join categorias on productos.categoria_id = categorias.categoria_id
	join detalle_pedidos on productos.producto_id = detalle_pedidos.producto_id
	group by producto, categoria
),
productos_rankeados as (
	select categoria, producto, unidades_vendidas, ingresos_generados,
	row_number() over (partition by categoria order by unidades_vendidas desc) as ranking
	from ventas_por_producto
)
select categoria, producto, unidades_vendidas, ingresos_generados
from productos_rankeados
where ranking = 1
order by categoria

/*
1. Crea una vista llamada empleados_altos_salarios que muestre empleados con salario mayor a 3000
*/
create view empleados_altos_salarios as
select * from empleados where salario > 3000;
select * from empleados_altos_salarios;

/*
2. Crea una vista llamada reporte_general que combine las tablas empleados y departamentos mostrando el nombre del
empleado, el departamento y el salario.
*/
create view reporte_general as
select nombre, departamento, salario from empleados;
select * from reporte_general;

/*
4. Crea una vista actualizable empleados_marketing y agrega un nuevo registro a través de ella.
*/
create view empleados_marketing as
select * from empleados;
insert into empleados_marketing (nombre, salario, departamento) values ('Ethan', 3000, 'Marketing');
select * from empleados_marketing;

/*
5. Elimina una vista existente con DROP VIEW y vuelve a crearla usando CREATE OR REPLACE VIEW.
*/
drop view if exists empleados_marketing;
create view empleados_marketing as
select * from empleados;
insert into empleados_marketing (nombre, salario, departamento) values ('Ethan', 3000, 'Marketing');
select * from empleados_marketing;