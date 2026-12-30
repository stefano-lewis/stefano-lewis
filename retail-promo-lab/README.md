# ¿Qué cupón conviene probar en tiendas?

**Recomendación del ejercicio · Pilotear S/ 15.** El cupón de S/ 30 obtuvo la mayor conversión, pero cada venta también costó más en descuentos. Comparado con el grupo sin cupón, solo el de S/ 15 mostró una mejora clara en margen por visita.

![Margen incremental por visita e intervalos frente al control](margen.png)

## Resultados del experimento simulado

Cada grupo tiene 10 000 visitantes únicos. Todas las cantidades monetarias están en soles.

| Oferta | Compras | Conversión | Ticket neto | Ingreso por visita | Margen por visita |
|:--|--:|--:|--:|--:|--:|
| Sin cupón | 1 954 | 19,54 % | 177,97 | 34,78 | 19,13 |
| S/ 15 | 2 512 | 25,12 % | 163,77 | 41,14 | **20,93** |
| S/ 30 | 2 685 | **26,85 %** | 149,97 | 40,27 | 18,52 |

**Por qué cambia la decisión.** Con S/ 15 se ganan 558 compras frente al control, pero se financian 2 512 descuentos. El margen adicional es S/ 18 046 en 10 000 visitas. Si activar esa oferta cuesta más de S/ 1,80 por visita adicionalmente al descuento, la mejora estimada se agota.

## Método

- Asignación aleatoria equilibrada antes de la compra. Una visita por persona y a lo sumo una compra. Control, A y B corresponden a S/ 0, S/ 15 y S/ 30.
- Margen por visita = suma de ventas a precio de lista menos costo de producto y descuentos, dividida entre todos los visitantes asignados. Quien no compra aporta cero. El ticket neto solo incluye compras.
- Las comparaciones de cada tratamiento con el mismo control se evalúan con errores estándar de diferencia de medias y ajuste de Bonferroni. Los dos contrastes comparten el control. No se prueba directamente A frente a B.
- La simulación fija las probabilidades de compra en 20 %, 25 % y 27 %, el costo en 45 % del precio y cinco precios equiprobables de S/ 100 a S/ 260 en pasos de S/ 40. Cada comprador tratado usa su cupón. Estos supuestos determinan el resultado esperado.

## Reproducir

Con Python 3.10 o posterior, desde la carpeta del proyecto, ejecuta `python analizar.py`. Solo requiere la biblioteca estándar. Genera visitas en memoria con semilla fija, ejecuta [SQL](metricas.sql), comprueba tamaños y visitas sin venta, y escribe [resultados.csv](resultados.csv). Para recrear la figura opcional, ejecuta `python -m pip install matplotlib` y luego `python grafico.py`.

## Antes de llevarlo a tiendas

Validaría la oferta con un piloto aleatorio por cliente, estratificado por tienda, con grupo de control concurrente. Mediría el margen después de devoluciones y costos de campaña, además de recompra a 30 días. Estos datos son íntegramente sintéticos y no representan resultados de una empresa.
