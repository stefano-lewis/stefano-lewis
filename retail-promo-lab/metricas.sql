-- Una fila por visitante asignado, incluyendo a quienes no compran.
CREATE VIEW detalle AS
SELECT *, venta - costo - descuento AS margen
FROM visitas;

CREATE VIEW resumen AS
SELECT grupo, COUNT(*) AS n, SUM(venta > 0) AS tickets,
       100.0 * SUM(venta > 0) / COUNT(*) AS conversion,
       AVG(venta - descuento) AS ingreso_visita,
       SUM(venta - descuento) * 1.0 / NULLIF(SUM(venta > 0),0) AS ticket_neto,
       AVG(descuento) AS subsidio,
       AVG(margen) AS margen_visita,
       (SUM(1.0*margen*margen) - SUM(margen)*1.0*SUM(margen)/COUNT(*))
           / (COUNT(*) - 1) AS varianza
FROM detalle GROUP BY grupo;

SELECT * FROM resumen ORDER BY grupo;
