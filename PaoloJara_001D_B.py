#MusicStore

albumes = { 'AL001': ['Tierra y Mar', 'Los Porteños', 'Rock', 2018, 'SonidoSur', True],
            'AL002': ['Noche Eterna', 'Dark Room', 'Metal', 2020, 'NightLabel', False],
            'AL003': ['Pop Hits 2020', 'Varios', 'Pop', 2018, 'GlobalBeats', False],
            'AL004': ['Alma Latina', 'C. reyes', 'Salsa', 2019, 'RitmoVivo', True],
            'AL005': ['Jazz en casa', 'The Blue Trio', 'Jazz', 2021, 'BlueNote', False],
            'AL006': ['Electronica 5.0', 'DJ Phantom', 'Electronica', 2023, 'WaveSound', False]}

catalogos = {'AL001': [9990, 8],
             'AL002': [11990, 0],
             'AL003': [7990, 15],
             'AL004': [9990, 4],
             'AL005': [13990, 2],
             'AL006': [8990, 7]}

def validar_titulos(titulos):
    return len(titulos.strip()) > 0

def año_lanzamiento(año):
    return int(año) > 0

def validar_precio(precio):
    return int(precio) > 0

def validar_copias(copias):
    return int(copias) >= 0

def menu():
    
        print('\n========== MENU PRINCIPAL ==========')
        print('1. Copias por genero\n2. Busqueda de Albumes por rango de precio\n3. Actualizar precio de Albumes')
        print('4. Agregar album\n5. Eliminar album\n6. Salir')
        print('====================================')

def leer_opcion():
    try:
        opcion = int(input('Ingrese una opcion valida: '))
        if 1 <= opcion <= 6:
            return opcion
        else:
            print('Debe ingresar una opcion valida.')
    except ValueError:
        print('Error: Debe ingresar un dato entero')

def copias_genero(albumes, catalogo, genero):
    total = 0
    for codigo, datos in albumes.items():
        if codigo[datos][3] == genero:
            for codigo, datos in catalogo.items():
                total += codigo[datos][2]

    print(total)

def busqueda_precio(p_min, p_max, catalogos, albumes):
    encontradas = []
    for codigo, datos in catalogos.items():
        if p_min <= datos[0] <= p_max and datos[1] > 0:
            encontradas.append(f"{albumes[codigo][0]}--{codigo}")
            encontradas.sort()
    if encontradas:
        print(f'Albumes encontrados: {encontradas}')
    elif not encontradas:
        print('No hay albumes en ese rango de precios.')

def buscar_codigo(diccionario, codigo):
    for codigo in diccionario:
        if codigo:
            return True
        else:
            return False
        
def codigo(codigo):
    if not validar_titulos(codigo):
        return False
    else:
        return True
    
def titulo(titulos):
    if not validar_titulos(titulos):
        return False
    else:
        return False
    
def artista(artista):
    if not validar_titulos(artista):
        return False
    else:
        return True

def genero(genero):
    if not validar_titulos(genero):
        return False
    else:
        return True
    
def año(año):
    if not año_lanzamiento(año):
        return False
    else:
        return True

def sello_discografico(sello):
    if not validar_titulos(sello):
        return False
    else:
        return True

def valor(precio):
    if not validar_precio(precio):
        return False
    else:
        return True

def copias(copias):
    if not validar_copias(copias):
        return False
    else:
        return True
    


while True:

    menu()
    opciones = leer_opcion()

    if opciones == 1:
        genero = input('Ingrese nombre de un genero musical: ')
        validar_titulos(genero)
        copias_genero(genero)
    
    elif opciones == 2:
        try:
            p_max = int(input('Indique el precio maximo: '))
            if not validar_precio(p_max):
                print('Error: El precio debe ser mayor que cero')
            else:
                try:
                    p_min = int(input('Indique el precio minimo: '))
                    if not validar_precio(p_min):
                        print('El precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo')
                    else:
                        busqueda_precio(p_min, p_max, catalogos, albumes)
                except ValueError:
                    print('Debe ingresar valores enteros')
        except ValueError:
            print('Debe ingresar valores enteros')


    elif opciones == 4:
        cod = input('Indique el codigo del album: ')
        if codigo(cod) == False:
            print('Error. El codigo no puede esta vacio ni contener solo espacios')
        else:
            titu = input('Indique el titulo: ')
            if titulo(titu) == False:
                print('Error. El titulo no puede estar vacio ni contener solo espacios')
            else:
                artist = input('Indique el artista: ')
                if artista(artist) == False:
                    print('Error. El artista no puede esta vacio ni contener solo espacios')
                else:
                    gen = input('indique el genero: ')
                    if genero(gen) == False:
                        print('Error. El genero no puede esta vacio ni contener solo espacios')
                    else:
                        año_salio = input('Indique el año de lanzamiento: ')
                        if año(año_salio) == False:
                            print('Error. El año tiene que ser un numero mayor que cero')
                        else:
                            sello = input('Indique el sello discografico: ')
                            if sello_discografico(sello) == False:
                                print('Error. El sello no puede estar vacio ni contener solo espacios')
                            else:
                                try:
                                    precio = int(input('Indique el precio: '))
                                    if valor(precio) == False:
                                        print('Error. precio tiene que ser un numero mayor que cero')
                                    else:
                                        cop = input('Indique la cantidad de copias: ')
                                        if copias(cop) == False:
                                            print('Error. La cantidad de copias tiene que ser un numero entero mayor o igual que cero.')
                                except ValueError:
                                    print('l')