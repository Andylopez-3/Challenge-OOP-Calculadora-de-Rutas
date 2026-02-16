Juego de Laberinto con Obstáculos – Implementación OOP

Este proyecto es una versión orientada a objetos de un juego de laberinto interactivo. Se basa en el concepto del laberinto generado en proyectos previos, pero aquí el enfoque principal está en estructurar el código usando clases y herencia, manteniendo la funcionalidad de búsqueda de caminos y manejo de obstáculos.

Características Principales

Estructura Orientada a Objetos

Obstaculo es la clase base para todos los tipos de obstáculos.

Edificio, Agua y Bloqueo heredan de Obstaculo, demostrando herencia jerárquica.

Mapa gestiona la matriz del laberinto, coordenadas de entrada/salida y obstáculos.

BFS implementa el algoritmo de búsqueda de rutas (BFS) usando composición: accede a Mapa sin heredar de ella.

Juego controla la interacción con el usuario, la configuración del mapa y la resolución del laberinto.

Gestión de Obstáculos

Agregar y quitar obstáculos dinámicamente.

Cada obstáculo se representa con un símbolo distinto (#, ~, X).

Validación de coordenadas para evitar conflictos con la entrada, salida o límites del mapa.

Búsqueda de Caminos

Algoritmo BFS encuentra la ruta más corta entre la entrada y la salida.

La ruta se marca en el mapa con *.

Posibilidad de reconfigurar el mapa tras cada búsqueda.

Interactividad

Menú para agregar/quitar obstáculos después de mostrar la ruta.

Entrada del usuario para dimensiones del mapa, coordenadas de inicio/fin y obstáculos.

Dependencias

Python 3.x

Librería estándar: collections (para deque)

Cómo Usar

Ejecutar el archivo Python.

Ingresar dimensiones del mapa (filas y columnas).

Configurar:

Coordenadas de entrada y salida.

Cantidad y tipo de obstáculos iniciales.

El juego mostrará la ruta encontrada y ofrecerá opciones para:

Agregar obstáculos

Quitar obstáculos

Salir del juego

Ejemplo de Uso

Filas del mapa: 5

Columnas del mapa: 5

Fila,columna de entrada: 0,0

Fila,columna de salida: 4,4

Cantidad de obstáculos: 2

Fila,columna del obstáculo: 1,2

Tipo de obstáculo: 1

Fila,columna del obstáculo: 2,3

Tipo de obstáculo: 2


Resultado en consola:

E . . . .                                                                                                                                     
. . # . .

. . . ~ .

. . . . .

. . . . S


El camino encontrado se mostrará con *, y el usuario podrá modificar los obstáculos para explorar nuevas rutas.

Enfoque Técnico

Uso de OOP para encapsular responsabilidades y facilitar extensibilidad.

Herencia para diferenciar tipos de obstáculos sin repetir código.

Composición para implementar BFS dentro de la clase Juego usando la instancia Mapa.

Validaciones estrictas de coordenadas y manejo de errores de entrada del usuario.

Limpieza de rutas previas antes de cada resolución para evitar inconsistencias.

Diferencia con el proyecto anterior

Si bien este proyecto mantiene la lógica de búsqueda de rutas y manejo de obstáculos como en la versión anterior, aquí:

Se reestructuró todo el código usando clases.

Se priorizó la organización, reutilización y legibilidad.

El flujo del juego se centralizó en la clase Juego, con métodos claros para configuración, resolución y menú de obstáculos.