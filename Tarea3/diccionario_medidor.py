# Escenario 4 - Eastron SDM630
# Angie Katherine Eraso Eraso

medidor = {
    "0x00": {
        "name": "Voltage L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },

    "0x06": {
        "name": "Current L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },

    "0x46": {
        "name": "Frequency",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

print("=" * 40)
print("REGISTROS DISPONIBLES")
print("=" * 40)
print("0x00 -> Voltage L1")
print("0x06 -> Current L1")
print("0x46 -> Frequency")

# Máximo de consultas permitidas
max_consultas = 3
consulta = 0

while consulta < max_consultas:

    registro = input("\nIngrese el registro que desea consultar: ")

    if registro not in medidor:
        print("❌ Registro no válido.")
        consulta += 1
        continue

    print("\n¿Qué dato desea consultar?")
    print("1. Nombre del registro")
    print("2. Fase")
    print("3. Formato de dato")
    print("4. Umbral de alarma")

    opcion = input("\nSeleccione una opción (1-4): ")

    if opcion == "1":
        campo = "name"

    elif opcion == "2":
        campo = "phase"

    elif opcion == "3":
        campo = "data_format"

    elif opcion == "4":
        campo = "alarm_threshold"

    else:
        print("❌ Opción no válida.")
        consulta += 1
        continue

    print("\n" + "=" * 40)
    print("RESULTADO DE LA CONSULTA")
    print("=" * 40)
    print(f"Registro seleccionado: {registro}")
    print(f"{campo} = {medidor[registro][campo]}")

    consulta += 1

print("\nLímite de consultas alcanzado.")
