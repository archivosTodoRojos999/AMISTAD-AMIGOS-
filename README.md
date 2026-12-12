# FRIIFORT CITY — La Paz, Mendoza

Abrí `index.html` en Chrome, Edge o Firefox (necesita internet: Three.js se carga desde jsDelivr).

## Controles
| Acción | PC | Celular (horizontal) |
|---|---|---|
| Caminar o manejar | WASD o flechas | joystick |
| Correr | Shift | botón CORRER |
| Cámara | arrastrar, Q/E, rueda | arrastrar |
| Subir o bajar de un vehículo | F | botón SUBIR / BAJAR |
| Enganchar o desenganchar el acoplado | G | botón ENGANCHAR |
| Bocina | H | botón BOCINA |
| Sirena (vehículos de emergencia) | L | botón SIRENA |
| Freno | Espacio | joystick hacia atrás |
| Mapa | M | botón Mapa |

Botones de arriba: hora del día, calidad gráfica (muestra los fps), sonido y pantalla completa.

En el mapa hay accesos directos: manejar un camión, manejar un auto, estación ACA y andén.

Para enganchar: retrocedé hasta el acoplado, alineado con él, y tocá ENGANCHAR.

## Qué hay
- Tránsito que circula solo y respeta 16 semáforos y 2 pasos a nivel.
- Policías, bomberos y ambulancias con luces y sirena.
- Trenes de distintos colores con parada en el andén, y trenes rotos en desvíos.
- Estación de servicio con surtidores y estacionamiento; los autos entran a cargar solos.
- Autos y camiones con acoplado para manejar.
- Sonido generado por el juego.

## Qué es real y qué no
- Real (OpenStreetMap): calles y sus nombres, vías, canales, contorno de plazas y zonas, lugares con nombre.
- Inventado para el juego: semáforos, vehículos, trenes, segunda vía y desvíos, diseño y ubicación exacta de la estación ACA, andén, casas y comercios comunes, árboles, faroles, apariencia de los edificios y diseño de la Plaza 9 de Julio.

## Modificar
Editá `fuente/plantilla.html` y ejecutá `python3 build.py` dentro de `fuente/`.

Datos del mapa © colaboradores de OpenStreetMap, licencia ODbL.
