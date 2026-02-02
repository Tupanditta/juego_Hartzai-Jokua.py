####################################################

# Autor: Ander Lifeng Sola
# Alias: Tupanditta :)
# Color Favorito: Azul Stich

# Fecha: Jv 04/12/2025
# Archivo: JUEGO_HartzaiJokua_1.1.py
# Descripción: Conecta 4.

####################################################

################################            CONSTANTES
A = 'x' #Ficha del jugador_1
B = 'O' #Ficha del jugador_2
W = '*' #Vacío

################################            FUNCIONES

#####       1. Crear y mostrar tabla

def crear_tabla(dimensiones):
  tablero = [[W for _ in range(dimensiones)]for _ in range(dimensiones)]
  return tablero #Devuelve un tablero NxN lleno de vacíos(W)

def mostrar_tabla(tablero): 
  print(' _^_'*(len(tablero)))
  for fila in range(len(tablero)):
    print('|', end=' ')
    for elemento in range(len(tablero)):
        print(tablero[fila][elemento], end=' | ')
    print()     
      
  print("\n") #Visual

def obtener_dimensiones():
  while True:
    try:
      entrada = input("Introduzca un número entero para las dimensiones del tablero (mínimo 4): ")
      dimensiones = int(entrada)
      if dimensiones < 4:
        print(f"Error: El tablero debe ser de al menos 4x4. Introdujiste {dimensiones}.")
      else:
        return dimensiones
    except ValueError:
      print("Error: El valor introducido no es un número entero válido.")

#####       2. Movimiento y colocar fichas

def colocar_ficha(columna, jugador, tablero):
  #Variables
  ficha = ''
  ultimo_vacio = 0 

  #Cuerpo General
  if jugador == '1': ficha = A
  else: ficha = B

  for fila in range(len(tablero)):
    if tablero[fila][columna] == W:
      ultimo_vacio = fila
      # Si es la ultima fila del todo (el suelo), la ponemos ahí
      if fila == (len(tablero) - 1): tablero[ultimo_vacio][columna] = ficha
    else:
      # Si encontramos una ocupada, ponemos en la anterior (ultimo_vacio)
      tablero[ultimo_vacio][columna] = ficha
      break #Ya he añadido la nueva ficha, termino el bucle
  
  return tablero

def movimiento_valido(columna, tablero): #No se puede añadir una ficha en una columna llena de fichas
  #Variables
  ancho_tablero = len(tablero)

  # Comprobamos que la columna exista (mayor que 0 y menor que el ancho)
  if columna < 0 or columna >= ancho_tablero: return False
  
  # Comprobamos que no esté llena (mirando la fila 0)
  elif tablero[0][columna] != W: return False

  return True #Booleano que dice si hay sitio en la columna para una ficha más

def turno(jugador, tablero):
  valido = False
  while not valido: #El bucle termina cuando el Jugador introduce un movimiento válido
    try:
      columna = int(input(f'Jugador {jugador}, introduce una columna: '))
      valido = movimiento_valido(columna, tablero) #Compruebo si el movimiento es válido
      if not valido:
        print("Columna no válida o llena.")
    except ValueError:
      print("la columna es un entero")

  tablero = colocar_ficha(columna, jugador, tablero) #Introduzco la nuevo ficha
  mostrar_tabla(tablero) #Muestro el tablero con la nuevo ficha

  if comprobar_tabla(tablero, jugador): #Compruebo si hay 4 fichas del Jugador 1 conectadas
    print("\n\n") #Visual
    print('¡ENHORABUENA!')
    print(f'Jugador {jugador} has ganado')
    return True #Se sale del bucle principal (El juego ha terminado)
  
  if tabla_llena(tablero): #Si anteriormente compruebo que el Jugador no tiene 4 fichas conectadas, compruebo si existen huecos libres para nuevas fichas
    print("\n\n") #Visual
    print('EMPATE')
    return True #Se sale del bucle principal (El juego ha terminado)
  
  return False

#####       3. Analizar tablero

def comprobar_tabla(tablero, jugador): 
  tamano = len(tablero)
  if jugador == '1': ficha = A
  else: ficha = B
      
  direcciones = [(0, 1), (1, 0), (1, 1), (1, -1)]

  for f in range(tamano):
    for c in range(tamano):
      # Solo comprobamos si la celda actual tiene la ficha del jugador
      if tablero[f][c] != ficha:
        continue

      for df, dc in direcciones:
        ganador = True
        for k in range(1, 4):
          nf, nc = f + (df * k), c + (dc * k)
          
          if not (0 <= nf < tamano and 0 <= nc < tamano and tablero[nf][nc] == ficha):
            ganador = False
            break
        
        if ganador:
          return True
  return False

def tabla_llena(tablero):
  return not any(W in fila for fila in tablero)


################################            FUNCIÓN GENERAL
def HartzaiJokua():
  #####   Variables
  terminado = False #Comienzo con False hasta que el juego termine; algún jugador conecta 4 fichas, o la tabla se llena

  #####   Llamar Funciones
  dimensiones = obtener_dimensiones()
  tablero = crear_tabla(dimensiones)
  mostrar_tabla(tablero)

  print("\n\n") #Visual

  while not terminado: #Termina cuando uno de los jugadores gana (conecta 4 fichas suyas)
    if turno('1', tablero): return 0
    if turno('2', tablero): return 0


################################            JUGAR
HartzaiJokua() 
