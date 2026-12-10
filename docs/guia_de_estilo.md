# Guía de estilo

Convenciones para mantener el mismo estilo en todos los notebooks.

## Redacción

*   Se escribe en español, de manera impersonal: "Es posible...", "Se utiliza...", "El método X permite...".
*   Primero se define el concepto, luego se muestra el ejemplo.
*   Los ejemplos son cortos, cercanos (frutas, ciudades, estudiantes) y se pueden ejecutar por separado.
*   Los errores frecuentes se resaltan con **Precaución:**.

## Estructura de un notebook

1.   Botón de Colab.
2.   Celda de configuración, solo si el notebook usa archivos.
3.   Definición.
4.   Operadores, métodos o temas, cada uno con su ejemplo.
5.   Sugerencia.
6.   Ejercicios.

Se usa # para los temas principales, ## para los subtemas y ### para los ejemplos.

## Código

*   Indentación de 2 espacios.
*   Nombres de variables y funciones en español y en snake_case.
*   Comentarios breves, solo cuando aportan algo.
*   En gráficas, se utiliza fig, ax = plt.subplots() y siempre se escribe título y nombre de los ejes.
*   Los datos se cargan con rutas relativas a la carpeta principal, por ejemplo, datos/ventas.csv.

## Archivos

*   Nombre: número de dos cifras, en minúsculas, sin tildes ni espacios (07_listas.ipynb).
*   Antes de guardar se recomienda reiniciar el kernel y ejecutar todo el notebook.
*   Al agregar un notebook, se debe actualizar la tabla del README.
