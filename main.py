juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    
}

# F U N C I O N E S  V E R I F I C A D O R A S  D E  D A T O S

def verificar_nuevo_precio(precio_actualizado):
    try:
        precio_actualizado = int(precio_actualizado)
                
        if precio_actualizado >= 0:
            return True
        else:
            return 0
    except:
        print("Debe ingresar valores enteros.")

def verificar_codigo(codigo):
    if codigo in juegos:   
        print("Codigo ya existente en el sistema")
        return False 
    else: 
        if len(codigo) > 0:
            return True
    

def verificar_titulo(titulo):
    if len(titulo) > 0:
        return True
    print("Titulo no puede estar vacío")
    return False

def verificar_plataforma(plataforma_consultada):
    if len(plataforma_consultada) > 0:
        return True
    print("La plataforma no puede estar vacía")
    return False

def verificar_genero(genero):
    if len(genero) > 0:
        return True
    print("El género no puede estar vacío")
    return False

def verificar_clasificacion(clasificacion):
    if clasificacion in ('E', 'T', 'M'):
        return True
    print("La clasificación solo puede ser E, T o N")
    return False

def verificar_multiplayer(multiplayer):
    if multiplayer in ('s', 'n'):
        if multiplayer == 's':
            multiplayer == True
        else:
            multiplayer == False
        return True
    print("Dato invalido")
    return False

def verificar_editor(editor):
    if len(editor) > 0:
        return True
    print("El editor no puede estar vacío")
    return False
    

def verificar_precio(precio):
    try:
        precio = int(precio)
        if precio > 0:
            return True
        
        return False
    except ValueError:
        print("Debe ser un n{umero entero mayor a 0")
        return False
    
def verificar_stock(stock):
    try:
        stock = int(stock)
        if stock >= 0:
            return True
        return False
    except ValueError:
        print("Debe ser un n{umero entero mayor o igual a 0")
        return False


#  F U N C I O N E S  D E  L A S  O P C I O N E S
def stock_plataforma(plataforma_usuario):
    juegos_disponibles = 0
    for numero_juego, valor_a_sacar in juegos.items():
        if valor_a_sacar[1].lower() == plataforma_usuario.lower():
            juegos_disponibles += inventario[numero_juego][1]
    
    if juegos_disponibles == 0:
        print(f"No hay juegos disponibles en {plataforma_usuario}.")
    else:
        print(juegos_disponibles)
    
        
        
def busqueda_precio(p_min, p_max):
    lista = []
    
    for codigo, valor in inventario.items():
        precio = valor[0]
        stock = valor[1]
        if precio >= p_min and precio <= p_max and stock > 0: 
            titulo = juegos[codigo][0]
                        
            lista.append(titulo + "--" + codigo)
    
    if len(lista) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        lista.sort()
        print(f"Los juegos encontrados son: {lista}")        
        
        
        
def actualizar_precio(codigo, nuevo_precio):
    if codigo.upper() in juegos:
        inventario[codigo][0] = nuevo_precio
        vnp = verificar_nuevo_precio(nuevo_precio)
        if vnp == True:
            print("Precio actualizado")
        return True
    else:
        print("El código no existe.")
        return False
    
def eliminar_juego(codigo):
    if codigo in juegos:
        del juegos[codigo]
        del inventario[codigo]
        print("Juego eliminado.")
        return True
    print("El código no existe.")
    return False

# F U N C I O N E S  D E L  U S U A R I O
def mostrar_menu():
    print('''========== MENÚ PRINCIPAL ==========
1. Stock por plataforma
2. Búsqueda de juegos por rango de precio
3. Actualizar precio de juego
4. Agregar juego
5. Eliminar juego
6. Salir
=====================================
''') 
    
def seleccionar():
    try:
        opcion = int(input("Ingrese opción: "))
        return opcion
    except:
        return 0
    
def usar_menu(opcion_usuario):
    match opcion_usuario:
        case 1:
            nombre_juego = input("Ingrese plataforma a consultar: ").lower().strip()
            consultar = verificar_plataforma(nombre_juego)
            if consultar == True:
                stock_plataforma(nombre_juego)
        case 2:
            while True:
                try:
                    precio_minimo = int(input("Ingrese precio mínimo: "))
                    precio_maximo = int(input("Ingrese precio máximo: "))
                    if precio_maximo >= 0 or precio_minimo >= 0:
                        busqueda_precio(precio_minimo, precio_maximo)
                    else:
                        print("El precio debe ser mayor a 0")
                    continuar = input("Desea buscar otro rango (s/n): ").lower().strip()
                    if continuar in ('n', 'no'):
                        break
                except ValueError:
                    print("Debre ingresar valors enteros")
        case 3:
            while True:
                codigo_juego = input("Ingrese código del juego: ").strip().upper()
                nuevo_precio = input("Ingrese nuevo precio: ").strip()
                
                actualizar_precio(codigo_juego, nuevo_precio)
                
                seguir = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if seguir in ('n', 'no', 'noo'):
                    break
        case 4:
            while True:
                codigo = input("Ingrese código del juego: ").upper().strip()
                v = verificar_codigo(codigo)
                if v == False:
                    break
                titulo = input("Ingrese titulo del juego: ").strip()
                v = verificar_titulo(titulo)
                if v == False:
                    break
                plataforma = input("Ingrese plataforma: ").strip()
                v = verificar_plataforma(plataforma)
                if v == False:
                    break
                genero = input("Ingrese género: ").strip()
                v = verificar_genero(genero)
                if v == False:
                    break
                clasificacion = input("Ingrese clasificacion: ").strip().upper()
                v = verificar_clasificacion(clasificacion)
                if v == False:
                    break
                multiplayer = input("¿Es multiplayer? (s/n): ")
                v = verificar_multiplayer(multiplayer)
                if v == False:
                    break
                editor = input("Ingrese editor: ")
                v = verificar_editor(editor)
                if v == False:
                    break
                precio = input("Ingrese precio: ")
                v = verificar_precio(precio)            
                if v == False:
                    break
                stock = input("Inrese stock: ")
                v = verificar_stock(stock)
                if v == False:
                    break
                print("Juego ingresado correctamente")
                continuar = input("Desea añadir otro juego (s/n): ").lower().strip()
                if continuar in ('n', 'no'):
                    break
        case 5:
            while True:
                codigo_juego = input("Ingrese código del juego: ").strip().upper()
                eliminar_juego(codigo_juego)
                continuar = input("Desea eliminar otro juego (s/n): ").lower().strip()
                if continuar in ('n', 'no'):
                    break
        case 6:
            print("Programa finalizado")
        case _:
            print("Debe seleccionar una opción válida.")

while True:
    mostrar_menu()
    opcion = seleccionar()
    usar_menu(opcion)
    if opcion == 6:
        break