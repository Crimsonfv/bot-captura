# Bot Multi-Instancia de Caza Shiny para Pokémon GBA

Bot automatizado para cazar Pokémon shiny en emuladores GBA, con soporte para ejecutar múltiples instancias simultáneamente.

## Características

- Soporte para múltiples instancias del emulador (1-8 ventanas simultáneas)
- Detección de shiny por análisis de píxeles
- Sistema de configuración visual con GUI
- Herramienta de captura de píxeles para nuevos Pokémon
- Múltiples estrategias de caza: Iniciales, Salvajes, Estáticos
- Sistema de notificaciones y screenshots automáticos
- Logging de sesiones y estadísticas

## Requisitos

### Software
- **Emulador:** VisualBoyAdvance-M (VBA-M)
- **Python:** 3.8 o superior
- **Sistema Operativo:** Windows (por ahora)

### Juegos Soportados
- Pokémon Ruby
- _(Más juegos en futuras versiones)_

## Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/botPokemon.git
cd botPokemon
```

### 2. Crear entorno virtual (recomendado)
```bash
python -m venv venv
venv\Scripts\activate  # En Windows
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar el emulador
Asegúrate de que tu emulador VBA-M esté configurado con:
- Controles de teclado según `bot/core/control.py`
- Input compartido habilitado (todas las instancias reciben el mismo input)

## Uso

### Primera vez (Configuración)
```bash
python main.py
```
El bot te pedirá:
1. Ruta del ejecutable del emulador
2. Ruta de la ROM de Pokémon

Esta configuración se guarda en `config.json`.

### Capturar píxeles de Pokémon
Antes de cazar un Pokémon, debes capturar sus píxeles:

```bash
python setup_tool.py --pokemon Treecko --window 0
```

Sigue las instrucciones en pantalla para capturar los píxeles del sprite shiny.

### Iniciar caza
```bash
python main.py
```

1. Selecciona cantidad de ventanas (1-8)
2. Espera a que se posicionen
3. Selecciona estrategia (Iniciales/Salvajes/Estáticos)
4. Ingresa el nombre del Pokémon
5. ¡A cazar!

## Estructura del Proyecto

```
botPokemon/
├── main.py                    # Punto de entrada principal
├── setup_tool.py              # Herramienta de captura de píxeles
├── requirements.txt           # Dependencias
├── README.md                  # Este archivo
├── PLAN_DESARROLLO.md         # Plan técnico detallado
├── TODO.md                    # Tareas pendientes
│
├── config.json                # Configuración (generado)
├── hunt_log.json              # Logs de sesiones (generado)
│
├── screenshots/               # Screenshots de shinies (generado)
│
└── bot/
    ├── core/                  # Núcleo del bot
    │   ├── controls.py        # Control de emulador
    │   ├── detector.py        # Detección de colores
    │   ├── window_manager.py  # Gestión de ventanas
    │   └── notifier.py        # Notificaciones
    │
    ├── strategies/            # Estrategias de caza
    │   ├── starter_hunt.py    # Caza de iniciales
    │   ├── wild_hunt.py       # Caza de salvajes
    │   └── static_hunt.py     # Caza de estáticos
    │
    ├── utils/                 # Utilidades
    │   ├── setup_gui.py       # GUI de configuración
    │   └── logger.py          # Sistema de logging
    │
    └── data/
        └── pokemon_db.json    # Base de datos de píxeles
```

## Estrategias de Caza

### 1. Iniciales (Starter Hunt)
Para Pokémon iniciales al comienzo del juego.
- Soportados: Treecko, Torchic, Mudkip

**Flujo:**
1. Avanza diálogos (A x3)
2. Espera aparición del Pokémon
3. Detecta si es shiny
4. Si no → Soft Reset

### 2. Salvajes (Wild Hunt)
Para Pokémon en rutas y hierba alta.

**Flujo:**
1. Camina en hierba
2. Espera encuentro aleatorio
3. Detecta si es shiny
4. Si no → Huye de batalla

### 3. Estáticos (Static Hunt)
Para legendarios y Pokémon estáticos.

**Flujo:**
1. Interactúa con el Pokémon (A)
2. Espera batalla
3. Detecta si es shiny
4. Si no → Soft Reset

## Configuración

### config.json
```json
{
  "emulator_path": "C:/ruta/al/emulador.exe",
  "rom_path": "C:/ruta/a/pokemon.gba",
  "key_bindings": {
    "A": "l",
    "B": "k",
    "Start": "e",
    "Select": "r",
    "Up": "w",
    "Down": "s",
    "Left": "a",
    "Right": "d"
  },
  "timings": {
    "after_press": 0.3,
    "soft_reset_wait": 5.0,
    "battle_start_wait": 3.0,
    "check_shiny_wait": 2.0
  },
  "color_tolerance": 5
}
```

### pokemon_db.json
```json
{
  "Treecko": [
    {
      "x_rel": 150,
      "y_rel": 210,
      "color": [45, 180, 150],
      "name": "cabeza"
    }
  ]
}
```

## Cómo Funciona

### Input Compartido
Todas las ventanas del emulador reciben el **mismo input simultáneamente**:
- Presionas `A` una vez → todas las ventanas presionan A
- Esto permite controlar 8 instancias como si fuera una

### Detección Multi-Ventana
El bot detecta colores en cada ventana individualmente:
- Captura screenshot de cada región
- Compara píxeles con la base de datos
- Notifica si encuentra shiny en alguna ventana

### Tolerancia de Color
Los píxeles no son exactamente iguales debido a compresión/antialiasing:
```python
# RGB esperado: [100, 150, 200]
# Con tolerance=5, acepta: [95-105, 145-155, 195-205]
```

## Performance

- **1 ventana:** ~100-200 resets/hora
- **8 ventanas:** ~800-1600 resets/hora
- **Odds de shiny:** 1/8192 (Gen III)
- **Tiempo promedio:** Variable según RNG

## Roadmap

- [x] Plan de desarrollo completo
- [ ] Sistema de configuración con GUI
- [ ] Lanzador multi-instancia
- [ ] Herramienta de captura de píxeles
- [ ] Detector de colores
- [ ] Estrategia de iniciales
- [ ] Estrategia de salvajes
- [ ] Estrategia de estáticos
- [ ] Sistema de notificaciones
- [ ] Logging y estadísticas
- [ ] Soporte para más juegos (Esmeralda, Rojo Fuego)
- [ ] Dashboard en tiempo real
- [ ] Detección de desincronización

## Contribuir

Este proyecto está en desarrollo activo. Las contribuciones son bienvenidas.

### Reportar Bugs
Abre un issue con:
- Descripción del problema
- Pasos para reproducir
- Logs relevantes

### Sugerir Features
Abre un issue con la etiqueta `enhancement`.

## Advertencias

- Este bot es para uso **educacional** y personal
- Requiere una ROM legal del juego
- No viola ningún TOS ya que opera localmente
- Úsalo bajo tu propia responsabilidad

## Licencia

MIT License - Ver `LICENSE` para más detalles

## Créditos

- Desarrollado con Python y amor por los shinies
- Usa `pyautogui` para automatización
- Inspirado en la comunidad de shiny hunting

## FAQ

### ¿Funciona con otros emuladores?
Por ahora solo VBA-M. Se puede adaptar a otros emuladores.

### ¿Funciona en Mac/Linux?
Requiere adaptaciones en `window_manager.py` y controles.

### ¿Puedo cazar varios Pokémon a la vez?
En estrategia de salvajes sí (ej: todos los Pokémon de una ruta).

### ¿Qué pasa si una ventana se desincroniza?
El bot lo detectará (feature en desarrollo) y alertará.

### ¿Puedo usar velocidad turbo del emulador?
Sí, pero ajusta los timings en `config.json`.

## Contacto

- GitHub: [Tu usuario]
- Issues: [Link al repo]/issues

---

**¡Buena suerte en tu caza de shinies!**
