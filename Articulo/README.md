# Integración de Técnicas de Programación en Sistemas de Control y Monitoreo Industrial mediante Python

**Angie Katherine Eraso Eraso**  
Ingeniería Electrónica - Universidad Nacional Abierta y a Distancia (UNAD)

## Resumen

La automatización industrial requiere herramientas de software capaces de supervisar procesos, administrar datos y optimizar recursos computacionales. En este trabajo se integran diferentes aplicaciones desarrolladas en Python orientadas al monitoreo y control de sistemas industriales. Se presenta un programa de regulación de presión para redes de gas natural, una estructura jerárquica de registros para el analizador de energía Eastron SDM630 y la optimización de un algoritmo de filtrado térmico mediante técnicas de programación eficientes. Los resultados evidencian que Python constituye una herramienta adecuada para el desarrollo de soluciones de supervisión, procesamiento de datos y automatización industrial.

**Palabras clave:** Python, automatización industrial, monitoreo, optimización, sistemas embebidos.

## 1. Introducción

La transformación digital de los procesos industriales ha incrementado la necesidad de desarrollar aplicaciones que permitan supervisar variables físicas, procesar información en tiempo real y ejecutar acciones de control seguras y eficientes. Los lenguajes interpretados, especialmente Python, ofrecen ventajas importantes debido a su facilidad de implementación, legibilidad y amplia disponibilidad de bibliotecas para ingeniería.

En este trabajo se integran tres desarrollos realizados en el curso de Lenguajes Interpretados, enfocados en el control de presión en redes de gas natural, la representación estructurada de registros industriales y la optimización de algoritmos de procesamiento de señales térmicas.

## 2. Desarrollo

### 2.1 Control de presión en red de gas natural

Se implementó un sistema de supervisión capaz de evaluar continuamente la presión de una red de gas natural. El algoritmo clasifica las condiciones de operación en diferentes rangos y ejecuta acciones específicas, como inyección de presión, operación nominal, purga de emergencia o detención inmediata ante condiciones críticas.

La solución permite establecer criterios de seguridad operativa y demuestra el uso de estructuras condicionales y ciclos para la toma automática de decisiones.

### 2.2 Representación de registros industriales mediante diccionarios anidados

Se desarrolló una estructura de datos basada en diccionarios anidados para representar registros del analizador de energía Eastron SDM630. La información almacenada incluye nombre de la variable, fase eléctrica, formato de datos y umbrales de alarma.

Además, se implementó una interfaz de consulta segura que permite al usuario acceder a la información de los registros mediante validación de opciones y limitación del número de consultas permitidas, mejorando la robustez del sistema.

### 2.3 Optimización de algoritmo de filtrado térmico

Se evaluó un algoritmo destinado al procesamiento de temperaturas de una caldera industrial. Inicialmente, el método utilizaba ciclos anidados, generando una complejidad temporal de O(N²).

Posteriormente se aplicó una estrategia de suma acumulada utilizando la función enumerate(), reduciendo la complejidad a O(N). Esta optimización permitió disminuir significativamente el tiempo de ejecución y mejorar la eficiencia computacional del sistema.

## 3. Resultados

Los desarrollos realizados permitieron aplicar conceptos fundamentales de programación orientados a la ingeniería:

- Implementación de estructuras de control para sistemas de supervisión industrial.
- Uso de diccionarios anidados para modelar dispositivos electrónicos.
- Aplicación de técnicas de validación para aumentar la seguridad de las consultas.
- Optimización de algoritmos mediante reducción de complejidad computacional.
- Integración de buenas prácticas de programación y documentación.

Los resultados obtenidos evidencian mejoras importantes tanto en la organización de los datos como en el rendimiento de los programas desarrollados.

## 4. Conclusiones

La integración de las actividades desarrolladas permitió comprender la importancia de la programación en aplicaciones industriales modernas. Python demostró ser una herramienta versátil para implementar sistemas de monitoreo, representar información proveniente de dispositivos electrónicos y optimizar procesos computacionales.

Adicionalmente, la experiencia permitió fortalecer competencias relacionadas con el análisis de algoritmos, validación de datos y diseño de soluciones orientadas a la automatización industrial. Las optimizaciones realizadas evidenciaron que pequeñas modificaciones en la estructura del código pueden generar mejoras significativas en el desempeño de una aplicación.

## Referencias

Becerra Sandoval, A. (2009). *Introducción a la programación con Python*. Pontificia Universidad Javeriana.

Dueñas Meza, J. M., Valdés Benjumea, J. J., & Rodríguez Niño, M. C. (2021). *Didáctica para el aprendizaje de algoritmos*. Sello Editorial UNAD.

Vaca, P. A. (2025). *Introducción a la programación con Python*. Repositorio Institucional UNAD.
