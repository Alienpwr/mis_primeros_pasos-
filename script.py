import os

print("--- SISTEMA DE RECONOCIMIENTO INICIAL ---")
# Pedimos una IP para "atacar" (puedes usar la de Google: 8.8.8.8)
ip = input("Introduce la IP objetivo: ")

print(f"Verificando conexión con {ip}...")
# Ejecutamos un comando de sistema (ping) desde Python
respuesta = os.system(f"ping -c 4 {ip}")

if respuesta == 0:
    print(f"EL OBJETIVO {ip} ESTÁ ACTIVO. LISTO PARA ESCANEAR.")
else:
    print(f"EL OBJETIVO {ip} NO RESPONDE.")