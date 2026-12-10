# Datos

Todos los archivos de esta carpeta son **simulados**: no corresponden a personas, empresas ni mediciones reales, y solo sirven para practicar. Se generan con el siguiente comando, desde la carpeta principal:

```bash
python scripts/generar_datos.py
```

## ventas.csv (1200 filas)

Columna | Descripción
--------|------------
id_venta | Identificador de la venta
fecha | Fecha de la venta (aaaa-mm-dd), entre 2024 y 2025
id_cliente | Cliente que compró, se relaciona con clientes.csv
id_producto | Producto vendido, se relaciona con productos.csv
cantidad | Unidades vendidas
medio_pago | Tarjeta, Efectivo o Transferencia

## productos.csv (9 filas)

Columna | Descripción
--------|------------
id_producto | Identificador del producto
producto | Nombre
categoria | Bebidas, Dulces o Artesanías
precio | Precio por unidad en pesos

## clientes.csv (120 filas)

Columna | Descripción
--------|------------
id_cliente | Identificador del cliente
ciudad | Ciudad de residencia
edad | Edad en años

## ventas_sucias.csv (312 filas)

Muestra de las ventas con errores intencionales (faltantes, repetidos, formatos mezclados y valores imposibles) para practicar la limpieza de datos. Se usa en el notebook 20.

## estudiantes.csv (200 filas)

Columna | Descripción
--------|------------
id_estudiante | Identificador del estudiante
jornada | Diurna o Nocturna
horas_estudio | Horas de estudio por semana
asistencia | Porcentaje de asistencia
nota_final | Nota entre 0.0 y 5.0

## temperaturas.csv (3288 filas)

Columna | Descripción
--------|------------
fecha | Día (aaaa-mm-dd), entre 2023 y 2025
ciudad | Bogotá, Medellín o Barranquilla
temperatura | Temperatura promedio simulada en °C
