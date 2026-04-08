# JECB
# EJEMPLO 9: Sistema de validacion de estudiante para examen final
# Ejercicio final de operadores
# Datos del estudiante ingresados por el sistema
nombre_estudiante = "Jefferson Castellanos"
promedio = 78
matricula_pagada = True
activo = True

# Datos institucionales
estudiante_registrado = nombre_estudiante
registro_oficial = nombre_estudiante   # misma referencia
alumnos_autorizados = ["Jefferson Castellanos", "Carlos Méndez", "Ana Ruiz"]

# Validaciones
promedio_valido = promedio >= 78     # Comparacion
estado_valido = matricula_pagada and activo     #Logicos
mismo_registro = estudiante_registrado is registro_oficial     # Identidad
autorizado = nombre_estudiante in alumnos_autorizados     # Pertenencia

# Resultados
print("Promedio valido:", promedio_valido)
print("Estado de cuenta y activa:", estado_valido)
print("¿Es el mismo registro oficial?", mismo_registro)
print("¿Esta en la lista de autorizados?", autorizado)

# Validacion fianl combinada
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print("¿Puede presentar el examen finsl?", puede_presentar_examen)