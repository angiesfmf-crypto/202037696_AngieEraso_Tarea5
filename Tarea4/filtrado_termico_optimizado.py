# TAREA 4 ESCENARIO 2
# Angie Katherine Eraso Eraso

def filtrar_ruido_termico(temperaturas):
    """
    Calcula el promedio acumulado de una secuencia de temperaturas.

    Parámetros:
        temperaturas (list): Lista de mediciones de temperatura.

    Retorna:
        list: Lista de promedios acumulados.
    """

    temperaturas_filtradas = []
    suma_acumulada = 0

    for i, temperatura in enumerate(temperaturas):
        suma_acumulada += temperatura
        promedio = suma_acumulada / (i + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


temperaturas_caldera = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000

resultado = filtrar_ruido_termico(temperaturas_caldera)

print("Primeros valores filtrados:")
print(resultado[:10])
