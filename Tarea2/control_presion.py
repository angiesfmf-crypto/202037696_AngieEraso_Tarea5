# Escenario 2: Dosificación de Presión en Red de Gas Natural - Angie Eraso

presion = float(input("Ingrese la presión actual en Bar: "))

for lectura in range(10):  # Realiza un máximo de 10 lecturas de presión

    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break  # Finaliza inmediatamente el ciclo por condición crítica de seguridad

    elif presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5  # Incrementa la presión cuando el valor es insuficiente

    elif 2.0 <= presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1  # Mantiene la operación normal con un ajuste gradual

    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8  # Reduce la presión cuando supera el rango nominal

    print("Lectura:", lectura + 1)
    print("Presión:", round(presion, 2), "Bar")
