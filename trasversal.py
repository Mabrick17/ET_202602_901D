paquetes = {
    'TW001': ['Caribe Express', 'relax', 7, True, False, 'Santiago'],
    'TW002': ['Aventura pataginia', 'aventura', 10, False, True, 'Puerto Montt'],
    'TW003': ['Europa Cultural', 'cultural', 15, True, True, 'Santiago'],
    'TW004': ['Altiplano Trek', 'Aventura', 8, False, True, 'Arica'],
    'TW005': ['Playa relax0', 'relax', 5, True, False, 'La Serena'],
    'TW006': ['Santiago Historico', 'cultural', 3, False, True, 'Santiago']
}
ofertas = {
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
    
def total_unidades(datos, paquetes, criterio):
    total = 0
    for codigo in datos:
        if datos[codigo][2].lower() == criterio.lower():
            total +=paquetes[codigo][1]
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
    if buscar_codigo(paquetes, codigo):
        paquetes[codigo][0] = nuevo_precio
        return True
    return False

def agregar_paquete(datos, paquetes, codigo, ficha, precio, unidades):
    if buscar_codigo(datos, codigo) or buscar_codigo(paquetes, codigo):
        return False
    datos[codigo] = ficha
    paquetes[codigo] = [precio, unidades]
    return True

def eliminar_paquete(datos, paquetes, codigo):
    if buscar_codigo(datos, codigo) and buscar_codigo(paquetes, codigo):
        del datos[codigo]
        del paquetes[codigo]
        return True
    return False    

while True:
    print("1. Cupos por tipo de paquete")
    print("2. Busqueda fr paquetes por rango de precio")
    print("3. Actualizar precio de paquete")
    print("4. Agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")
    opcion = leer_opcion()
    if opcion == 1:
        criterio = input("ingrese tipo: ").strip()
        total_unidades[paquetes, ofertas, criterio]
    elif opcion == 2:
        while True:
            try:
                minimo = int(input("ingrese minimo: "))
                maximo = int(input("ingrese maximo: "))
                if 0 <= minimo <= maximo:
                    break
                print("rango invalido.")
            except ValueError:
                print("debe ingresar valores enteros.")
        buscar_precio(paquetes, ofertas, minimo, maximo)
    elif opcion == 3:
        seguir = 's'
        while seguir == 's':
            codigo = input("codigo: ").strip().upper()
            try:
                precio = int(input("nuevo precio: "))
                if precio <= 0:
                    print("precio invalido.")
                elif actualizar_precio(paquetes, codigo, precio):
                    print("precio de paquete actualizado :D ")
                else:
                    print("El codigo NO existe :C")
            except ValueError:
                print("debe ser un valor entero")
            seguir = input("¿desea actualizar otro s/n?: ").strip().lower()
            while not validar_sn:
                seguir = input("ingrese s o n").strip().lower()
    elif opcion == 4:
        codigo = input("codigo: ").strip().upper()
        if not validar_texto(codigo) or buscar_codigo(paquetes, codigo):
            print("codigo invalido o duplicado")
            continue
        autor = input("autor: ").strip()
        if not validar_texto(autor):
            print("dato invalido: autor")
            continue
        tipo = input("tipo de viaje: ").strip()
        if not validar_texto(tipo):
            print("dato invalido: tipo")
            continue
        pais_origen = input("pais_origen: ").strip()
        if not validar_texto(pais_origen):
            print("dato invalido: pais_origen")
            continue
        es_convuelo = input("con vuelo s/n?")
        if not validar_sn(es_convuelo):
            print("dayo invalido: es_convuelo")
            continue
        try:
            precio = int(input("precio: "))
            unidades = int(input("ingrese unidades: "))
        except ValueError:
            print("ingrese valores enteros.")
            continue
        ficha = [codigo, autor, tipo, paquetes, pais_origen, es_convuelo == "s"]
        if agregar_paquete(paquetes, ofertas,codigo,ficha,precio,unidades):
            print("registro agregado.")
        else:
            print("codigo duplicado")
    elif opcion == 5:
        codigo = input("codigo; ").strip().upper
        if eliminar_paquete(paquetes,ofertas,codigo,):
            print("registro eliminado")
        else:
            print("el codigo no existe")
    else:
        print("fin del programa")
        break
