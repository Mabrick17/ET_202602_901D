paquetes = {
    'TW001': ['Caribe Express', 'relax', 7, True, False, 'Santiago'],
    'TW002': ['Aventura pataginia', 'aventura', 10, False, True, 'Puerto Montt'],
    'TW003': ['Europa Cultural', 'cultural', 15, True, True, 'Santiago'],
    'TW004': ['Altiplano Trek', 'Aventura', 8, False, True, 'Arica'],
    'TW005': ['Playa relax0', 'relax', 5, True, False, 'La Serena'],
    'TW006': ['Santiago Historico', 'cultural', 3, False, True, 'Santiago']
}
ofertta = {
    'TW001': [850000, 20],
    'TW002': [620000, 12],
    'TW003': [2990000, 0],
    'TW004': [480000, 8],
    'TW005': [390000, 15],
    'TW006': [180000, 25]
}

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion"))
            if 1 <= opcion <= 6:
                return opcion
        except ValueError:
            pass
        print("ingrese una opcion valida.")


def validar_texto(texto):
    return texto.strip() != ""

def validar_sn(valor):
    return valor == 's' or valor == 'n'

def validar_cupo(paquetes, oferta, tipo):
    for tipo in oferta:
        if paquetes == tipo:
            return True
        return False

def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
        return False
    
def total_unidades(datos, stock, criterio):
    total = 0
    for codigo in datos:
        if datos[codigo][2].lower() == criterio.lower():
            total +=stock[codigo][1]
    print("total de unidades", total)

def buscar_precio(paquetes, oferta, minimo, maximo):
    resultados = []
    for codigo in paquetes:
        if minimo <= paquetes[codigo][0] <= maximo and paquetes[codigo][1] > 0:
            resultados.append(oferta[codigo][0] + '--' + codigo)
    resultados.sort()
    if len(resultados) == 0:
        print("no hay registros en ese rango")
    for resultado in resultados:
        print(resultado)

def actualizar_precio(oferta, codigo, nuevo_precio):
    


    

while True:
    opciom = leer_opcion
    print("1. Cupos por tipo de paquete")
    print("2. Busqueda fr paquetes por rango de precio")
    print("3. Actualizar precio de paquete")
    print("4. Agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")

