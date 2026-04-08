# JECB
# EJEMPLO 4: Promocion en tienda
# Operadores logicos

descuento_activado = False
es_cliente_vip = True

# Gana un cupon si tiene descuento activado 0 si es cliente VIP
print("¿Obtiene cupon?", descuento_activado or es_cliente_vip)   #True