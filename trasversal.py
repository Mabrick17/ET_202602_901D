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

def validar_codigo(codigo):
    

while True:
    opciom = leer_opcion
    print("1.")
    print("2.")
    print("3.")
    print("4.")
    print("5.")
    print("6.")
    