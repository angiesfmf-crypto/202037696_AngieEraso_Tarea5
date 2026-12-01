Tarea 3 - Diccionario de registros Eastron SDM630

Autor: Angie Katherine Eraso Eraso

Descripción:

Se implementó un diccionario anidado en Python para representar registros del analizador de energía Eastron SDM630.

Registros utilizados:
- 0x00: Voltage L1
- 0x06: Current L1
- 0x46: Frequency

Mejora aplicada:

Se incorporó un límite máximo de consultas para evitar ciclos indefinidos, siguiendo la retroalimentación del tutor y las buenas prácticas de programación segura.
