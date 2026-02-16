from collections import deque        # Importamos deque para BFS (cola eficiente)

# ===== CLASES DE OBSTÁCULOS =====
class Obstaculo:
    # Clase base para cualquier obstáculo
    def __init__(self, fila, columna, simbolo):             #self es una forma de llamarse a si mismo dentro de la clase
        self.fila = fila                  # Fila del obstáculo
        self.columna = columna            # Columna del obstáculo
        self.simbolo = simbolo            # Símbolo que representa el obstáculo en el mapa

    def colocar(self, matriz):                                             #self es una forma de decir que este objeto llamo a este metodo
        # Coloca el obstáculo en la matriz del mapa
        matriz[self.fila][self.columna] = self.simbolo

    def quitar(self, matriz):
        # Quita el obstáculo de la matriz si existe
        if matriz[self.fila][self.columna] == self.simbolo: # Solo quita si el símbolo actual coincide con el del obstáculo
            matriz[self.fila][self.columna] = "." # Deja la celda vacía (".") al quitar el obstáculo

# Clases específicas de obstáculos
class Edificio(Obstaculo):              # heredamos de la clase Obstaculo
    def __init__(self, fila, columna):
        super().__init__(fila, columna, "#")   # Edificio representado por "#"
                                                #usamos super para llamar al constructor de la clase base
class Agua(Obstaculo):                                                         #ESTO ES UNA HERENCIA JERARQUICA
    def __init__(self, fila, columna):                         #llamamos al constructor para usar los atributos de la clase base
        super().__init__(fila, columna, "~")   # Agua representada por "~"

class Bloqueo(Obstaculo):
    def __init__(self, fila, columna):
        super().__init__(fila, columna, "X")   # Bloqueo representado por "X"

# ===== CLASE MAPA =====
class Mapa:
    def __init__(self, cantidad_filas, cantidad_columnas): # Constructor que inicializa el mapa con las dimensiones dadas
        self.cantidad_filas = cantidad_filas # Guarda la cantidad de filas del mapa
        self.cantidad_columnas = cantidad_columnas # Guarda la cantidad de columnas del mapa
        # Creamos la matriz inicial vacía (".")
        self.matriz_laberinto = [["." for _ in range(cantidad_columnas)] for _ in range(cantidad_filas)]
        self.coordenada_entrada = None         # Coordenada de inicio
        self.coordenada_salida = None          # Coordenada de fin
        self.lista_obstaculos = []        # Lista de obstáculos agregados

    def mostrar(self):
        # Imprime la matriz del mapa en consola
        for fila in self.matriz_laberinto:
            print(" ".join(fila))
        print()

    def validar_coordenada(self, fila, columna):
        # Verifica si la coordenada está dentro del mapa
        return 0 <= fila < self.cantidad_filas and 0 <= columna < self.cantidad_columnas

    def colocar_entrada(self, fila, columna):
        self.coordenada_entrada = (fila, columna)   # Guardamos la entrada
        self.matriz_laberinto[fila][columna] = "E" # Marcamos en la matriz

    def colocar_salida(self, fila, columna):  
        self.coordenada_salida = (fila, columna)    # Guardamos la salida
        self.matriz_laberinto[fila][columna] = "S" # Marcamos en la matriz

    def agregar_obstaculo(self, obstaculo):
        # Agrega cualquier obstáculo si la coordenada es válida
        if self.validar_coordenada(obstaculo.fila, obstaculo.columna): # Verificamos que la coordenada del obstáculo sea válida antes de agregarlo
            obstaculo.colocar(self.matriz_laberinto)    # Coloca en la matriz
            self.lista_obstaculos.append(obstaculo) # Lo guarda en la lista

    def quitar_obstaculo(self, fila, columna):
        # Busca y quita el obstáculo que coincida con la coordenada
        for obstaculo in self.lista_obstaculos: # Recorremos la lista de obstáculos para encontrar el que está en la coordenada dada
            if obstaculo.fila == fila and obstaculo.columna == columna: # Si encontramos el obstáculo en la coordenada dada
                obstaculo.quitar(self.matriz_laberinto) # Lo quitamos de la matriz
                self.lista_obstaculos.remove(obstaculo) # Lo eliminamos de la lista de obstáculos para mantenerla actualizada
                return

    def es_accesible(self, fila, columna):
        # Determina si la celda se puede recorrer (no obstáculos ni entrada)
        return self.validar_coordenada(fila, columna) and self.matriz_laberinto[fila][columna] not in ["#", "~", "X", "E"]

    def limpiar_ruta(self):
        # Limpia los "*" que representan la ruta encontrada previamente
        for fila in range(self.cantidad_filas): # Recorremos cada fila de la matriz
            for columna in range(self.cantidad_columnas): # Recorremos cada columna de la matriz
                if self.matriz_laberinto[fila][columna] == "*": # Si encontramos un "*" que representa la ruta encontrada previamente
                    self.matriz_laberinto[fila][columna] = "." # Lo limpiamos dejando la celda vacía (".") para que el mapa quede listo para una nueva búsqueda

# ===== CLASE BFS =====
class BFS:
    def __init__(self, mapa_laberinto ):           #mapa-laberinto es una instancia de la clase Mapa
        self.mapa_laberinto = mapa_laberinto  # Recibe el mapa donde se va a buscar la ruta

    def encontrar_ruta(self):
        # Devuelve la ruta encontrada desde entrada hasta salida o None si no hay
        if not self.mapa_laberinto.coordenada_entrada or not self.mapa_laberinto.coordenada_salida:
            return None                         #composicion : accede a los atributos de otra clase dentro de una clase
                                                # pero no es suyo , puede usar pero no heredar de ella

        cola_busqueda = deque([self.mapa_laberinto.coordenada_entrada])   # Cola para BFS
        diccionario_ruta = {self.mapa_laberinto.coordenada_entrada: None} # Diccionario para reconstruir ruta
        lista_direcciones = [(1,0),(-1,0),(0,1),(0,-1)] # Movimientos posibles (abajo, arriba, derecha, izquierda)

        while cola_busqueda: # Mientras haya celdas por explorar en la cola
            coordenada_actual = cola_busqueda.popleft() # Sacamos la siguiente coordenada a explorar de la cola
            if coordenada_actual == self.mapa_laberinto.coordenada_salida: # Si llegamos a la salida, reconstruimos y devolvemos la ruta encontrada
                return self._reconstruir(diccionario_ruta, self.mapa_laberinto.coordenada_salida) # Llamamos al método privado _reconstruir para obtener la ruta desde la salida hasta la entrada usando el diccionario de ruta
            for desplazamiento_fila, desplazamiento_columna in lista_direcciones: # Recorremos cada una de las direcciones posibles para explorar las celdas adyacentes
                nueva_fila, nueva_columna = coordenada_actual[0]+desplazamiento_fila, coordenada_actual[1]+desplazamiento_columna # Calculamos la nueva coordenada a explorar sumando el desplazamiento a la coordenada actual
                if self.mapa_laberinto.es_accesible(nueva_fila, nueva_columna) and (nueva_fila, nueva_columna) not in diccionario_ruta: # Verificamos si la nueva coordenada es accesible (no es un obstáculo ni la entrada) y no ha sido visitada antes (no está en el diccionario de ruta)
                    diccionario_ruta[(nueva_fila,nueva_columna)] = coordenada_actual # Guardamos en el diccionario de ruta que la nueva coordenada fue alcanzada desde la coordenada actual, esto nos permitirá reconstruir el camino más adelante
                    cola_busqueda.append((nueva_fila,nueva_columna)) # Agregamos la nueva coordenada a la cola para seguir explorando desde ella en futuras iteraciones del BFS
        return None

    def _reconstruir(self, diccionario_ruta, coordenada_salida):
        # Reconstruye el camino desde la salida hasta la entrada usando el diccionario de ruta
        camino_encontrado = []
        coordenada_actual = coordenada_salida  # Empezamos desde la salida y vamos retrocediendo hasta la entrada usando el diccionario de ruta
        while coordenada_actual: # Mientras haya una coordenada actual (no llegamos a la entrada que tiene valor None en el diccionario)
            camino_encontrado.append(coordenada_actual) # Agregamos la coordenada actual al camino encontrado
            coordenada_actual = diccionario_ruta[coordenada_actual] # Actualizamos la coordenada actual a su predecesora en el camino usando el diccionario de ruta, esto nos permite ir retrocediendo desde la salida hasta la entrada
        return list(reversed(camino_encontrado)) # devolvemos el camino encontrado en orden desde la entrada hasta la salida

# ===== CLASE JUEGO =====
class Juego:

    def __init__(self, cantidad_filas, cantidad_columnas): # Constructor que inicializa el juego creando el mapa y el algoritmo de búsqueda
        self.mapa_laberinto = Mapa(cantidad_filas,cantidad_columnas) # Creamos el mapa con las dimensiones dadas
        self.algoritmo_busqueda = BFS(self.mapa_laberinto) # Creamos la instancia del algoritmo de búsqueda pasando el mapa para que pueda acceder a él y encontrar la ruta

    def pedir_coordenada(self, mensaje):
        # Pide coordenadas al usuario hasta que sean válidas
        while True:
            try:
                fila, columna = map(int, input(mensaje).split(','))
                if self.mapa_laberinto.validar_coordenada(fila,columna): # Verificamos que la coordenada ingresada por el usuario sea válida dentro del mapa antes de devolverla
                    return fila, columna
                else:
                    print("Coordenada fuera del rango.")
            except ValueError: # Si el usuario no ingresa dos números separados por coma, se captura la excepción y se muestra un mensaje de error
                print("Formato inválido. Use fila,columna.")

    def pedir_tipo_obstaculo(self):
        # Pide al usuario el tipo de obstáculo hasta que sea válido
        while True:
            tipo_obstaculo = input("Tipo de obstáculo: 1=Edificio, 2=Agua, 3=Bloqueo: ") #pedimos al usuario que ingrese el tipo de obstaculo
            if tipo_obstaculo in ["1","2","3"]:  # Verificamos que el tipo de obstáculo ingresado sea válido (1, 2 o 3) antes de devolverlo
                return tipo_obstaculo
            print("Tipo inválido. Elija 1, 2 o 3.")

    def agregar_obstaculo_usuario(self):
        # Permite al usuario agregar un obstáculo
        fila, columna = self.pedir_coordenada("Fila,columna del obstáculo: ")
        tipo_obstaculo = self.pedir_tipo_obstaculo()
        if tipo_obstaculo=="1": # si elige 1 agregamos un edificio , llamando a la clase edificio 
            self.mapa_laberinto.agregar_obstaculo(Edificio(fila,columna))
        elif tipo_obstaculo=="2":  # si elige 2 agregamos un agua , llamando a la clase agua
            self.mapa_laberinto.agregar_obstaculo(Agua(fila,columna))
        elif tipo_obstaculo=="3":  # si elige 3 agregamos un bloqueo , llamando a la clase bloqueo
            self.mapa_laberinto.agregar_obstaculo(Bloqueo(fila,columna))

    def quitar_obstaculo_usuario(self):
        # Permite al usuario quitar un obstáculo
        fila, columna = self.pedir_coordenada("Fila,columna del obstáculo a quitar: ")
        self.mapa_laberinto.quitar_obstaculo(fila,columna)

    def configurar(self):
        # Configuración inicial del juego (entrada, salida y obstáculos)
        fila_entrada, columna_entrada = self.pedir_coordenada("Fila,columna de entrada: ")
        self.mapa_laberinto.colocar_entrada(fila_entrada,columna_entrada) # Colocamos la entrada en el mapa usando el método colocar_entrada de la clase Mapa
        fila_salida, columna_salida = self.pedir_coordenada("Fila,columna de salida: ")
        self.mapa_laberinto.colocar_salida(fila_salida,columna_salida) # Colocamos la salida en el mapa usando el método colocar_salida de la clase Mapa
        cantidad_obstaculos = int(input("Cantidad de obstáculos: ")) # Pedimos al usuario la cantidad de obstáculos que desea agregar inicialmente al mapa
        for _ in range(cantidad_obstaculos): # Repetimos el proceso de agregar obstáculos la cantidad de veces que el usuario indicó
            self.agregar_obstaculo_usuario() # Llamamos al método agregar_obstaculo_usuario para permitir al usuario ingresar las coordenadas y el tipo de cada obstáculo que desea agregar al mapa

    def resolver(self):
        # Resuelve el juego: encuentra la ruta y la dibuja
        self.mapa_laberinto.limpiar_ruta() # Limpiamos cualquier ruta anterior del mapa para que el nuevo resultado se muestre correctamente sin interferencias de rutas anteriores
        camino_encontrado = self.algoritmo_busqueda.encontrar_ruta() # llamamos al metodo de encontrar ruta , para resolver el juego
        if camino_encontrado: # Si se encontró una ruta, la marcamos en el mapa con "*"
            for fila, columna in camino_encontrado[1:-1]: # Recorremos el camino encontrado excepto la entrada y la salida (que no se marcan con "*") para marcarlo en el mapa
                self.mapa_laberinto.matriz_laberinto[fila][columna] = "*"
            print("Ruta encontrada:")
        else: # Si no se encontró ninguna ruta, informamos al usuario que no hay ruta posible
            print("No hay ruta posible.")
        self.mapa_laberinto.mostrar() # Mostramos el estado actual del mapa despues de la resolucion
        self.menu_obstaculos() # llamamos al menu de obstaculo , para que el usuario pueda seguir interactuando con el juego

    def menu_obstaculos(self):
        # Menú interactivo después de mostrar la ruta
        while True:
            opcion = input("Agregar (a), quitar (q) obstáculo o salir (s): ").lower()
            if opcion=="a": # si quiere agregar  , llamamos al metodo agregar , y al de resolver para mostrar el nuevo resultado con el obstaculo agregado
                self.agregar_obstaculo_usuario()
                self.resolver()
                break
            elif opcion=="q": # si quiere quitar , llamamos al metodo quitar , y al de resolver para mostrar el nuevo resultado con el obstaculo quitado
                self.quitar_obstaculo_usuario()
                self.resolver()
                break
            elif opcion=="s": # si quiere salir , mostramos un mensaje de despedida y terminamos el juego
                print("Juego terminado.")
                break
            else: # Si el usuario ingresa una opción inválida, mostramos un mensaje de error y volvemos a pedir la opción hasta que ingrese una válida
                print("Opción inválida.")

# ===== FUNCION PRINCIPAL =====
def main():
    cantidad_filas = int(input("Filas del mapa: ")) # Pedimos al usuario la cantidad de filas para el mapa y la convertimos a entero
    cantidad_columnas = int(input("Columnas del mapa: ")) # Pedimos al usuario la cantidad de columnas para el mapa y la convertimos a entero
    juego = Juego(cantidad_filas,cantidad_columnas) # Creamos una instancia del juego con las dimensiones dadas, esto inicializa el mapa y el algoritmo de búsqueda
    juego.configurar() # Llamamos al método configurar para que el usuario pueda ingresar la entrada, la salida y los obstáculos iniciales antes de resolver el juego
    juego.resolver() # Llamamos al método resolver para encontrar la ruta desde la entrada hasta la salida y mostrar el resultado, luego se muestra el menú de obstáculos para que el usuario pueda seguir interactuando con el juego

if __name__=="__main__":
    main()
    
