import random

# Generar PIN aleatorio de 4 dígitos
pin_secreto = str(random.randint(1000, 9999))
intentos = 0

print("=== DESCUBRÍ EL PIN ===")
print("Tenés 3 intentos para adivinar el PIN de 4 dígitos.")
print()

while intentos < 3:

    intento = input(f"Intento {intentos + 1}/3 - Ingresá el PIN: ")

    # Validar que tenga 4 caracteres y sean todos números
    if len(intento) != 4 or not intento.isdigit():
        print("Entrada inválida. Debe tener exactamente 4 dígitos numéricos.")
        print()
        continue  # No consume intento

    # Verificar si acertó
    if intento == pin_secreto:
        print()
        print("¡Correcto! Adivinaste el PIN:", pin_secreto)
        break

    # Contar cuántos dígitos son correctos (existen en el PIN)
    correctos = 0
    for digito in intento:
        if digito in pin_secreto:
            correctos += 1

    # Contar cuántos están en la posición correcta
    en_posicion = 0
    for i in range(4):
        if intento[i] == pin_secreto[i]:
            en_posicion += 1

    intentos += 1
    print("Incorrecto.")
    print("Dígitos correctos:", correctos)
    print("En posición correcta:", en_posicion)
    print()

else:
    # Se agotaron los intentos
    print("Sistema bloqueado. La clave correcta era:", pin_secreto)