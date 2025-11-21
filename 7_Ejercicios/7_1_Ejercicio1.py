paquetes_manana: str = input("Ingrese la cantidad de paquetes enviados en la mañana: ")
paquetes_manana = int(paquetes_manana)

paquetes_tarde: str = input("Ingrese la cantidad de paquetes enviados en la tarde: ")
paquetes_tarde = int(paquetes_tarde)

paquetes_noche: str = input("Ingrese la cantidad de paquetes enviados en la noche: ")
paquetes_noche = int(paquetes_noche)

total: int = paquetes_manana + paquetes_tarde + paquetes_noche
print("Total de paquetes procesados en la jornada:", total)