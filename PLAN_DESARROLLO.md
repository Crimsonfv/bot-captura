# Plan de Desarrollo: Bot Multi-Instancia de Caza Shiny

## Contexto del Proyecto

**Objetivo:** Crear un bot avanzado para cazar Pokémon shiny en emuladores de GBA (VisualBoyAdvance), capaz de ejecutar múltiples instancias simultáneamente.

**Tecnologías:**
- `pyautogui` - Control y detección de píxeles
- `pygetwindow` - Gestión de ventanas
- `tkinter` - Configuración inicial (GUI)
- `subprocess` - Lanzar emuladores

**Característica Clave:**
Todas las instancias del emulador reciben el **mismo input simultáneamente**. Esto simplifica el control (un comando afecta todas) y solo necesitamos detectar colores en diferentes regiones de la pantalla.

---

## Estado Actual del Proyecto

### Archivos Existentes:
```
botPokemon/
├── main.py (vacío)
├── requirements.txt (dependencias instaladas)
├── ruta_guardada.json (config antigua del emulador)
├── bot/
│   ├── core/
│   │   ├── control.py (funciones básicas de control con teclas)
│   │   └── DetectarColores.py (vacío)
│   ├── data/
│   │   └── pokemonDb.json (vacío)
│   ├── strategies/
│   │   ├── pokemonEstaticos.py (vacío)
│   │   ├── pokemonIniciales.py (vacío)
│   │   └── pokemonSalvajes.py (vacío)
│   └── utils/
│       └── rutas.py (GUI básica de selección de archivo)
```

### Controles Configurados (bot/core/control.py):
```python
A = 'l'
B = 'k'
Start = 'e'
Select = 'r'
Up = 'w'
Down = 's'
Left = 'a'
Right = 'd'
```

---

## Problemas Críticos Identificados

### 1. ⚠️ Tolerancia de Color (CRÍTICO)
Los píxeles nunca son exactamente iguales debido a antialiasing y compresión.

**Solución:**
```python
def colors_match(color1, color2, tolerance=5):
    return all(abs(c1 - c2) <= tolerance for c1, c2 in zip(color1, color2))
```

### 2. ⚠️ Desincronización de Ventanas
Aunque todas reciban el mismo input, pueden desincronizarse por:
- RNG del juego
- Ventana colgada
- Timings diferentes en batallas

**Solución:** Sistema de verificación de estado (opcional pero recomendado)

### 3. ⚠️ Configuración del Emulador
Verificar que Visual Boy Advance esté configurado para input compartido.

---

## Arquitectura del Sistema

```
┌─────────────────────────────────────────┐
│         main.py (Orquestador)           │
└──────────────┬──────────────────────────┘
               │
    ┌──────────┼──────────┐
    │          │          │
    ▼          ▼          ▼
┌────────┐ ┌────────┐ ┌───────────┐
│ Setup  │ │ Window │ │ Strategy  │
│  GUI   │ │Manager │ │ Selector  │
└────────┘ └────────┘ └───────────┘
               │             │
               ▼             ▼
        ┌────────────┐ ┌──────────┐
        │  Controls  │ │ Detector │
        │ (Global)   │ │(Regions) │
        └────────────┘ └──────────┘
               │             │
               └──────┬──────┘
                      ▼
              ┌───────────────┐
              │  8 Ventanas   │
              │ (Input = 1x)  │
              │ (Detect = 8x) │
              └───────────────┘
```

---

## Fases de Desarrollo

### FASE 0: Documentación de Setup del Emulador
**Estado:** ⏸️ Pendiente

**Tareas:**
- [ ] Documentar configuración de VBA para input compartido
- [ ] Crear guía de setup recomendado
- [ ] Validar soporte de múltiples instancias

---

### FASE 1: Sistema de Configuración Inicial
**Estado:** ⏸️ Pendiente

**Objetivo:** Setup automático con GUI para rutas y configuración.

**Archivo:** `bot/utils/setup_gui.py`

**Funcionalidad:**
```python
def check_or_create_config():
    # Verifica si config.json existe
    # Si no existe o rutas son inválidas:
    #   - Lanza GUI con tkinter
    #   - Pide emulator_path
    #   - Pide rom_path
    #   - Guarda en config.json
    # Retorna configuración
```

**Archivo de Configuración:** `config.json`
```json
{
  "emulator_path": "E:/visualboy/visualboyadvance-m.exe",
  "rom_path": "E:/ROMs/PokemonEsmeralda.gba",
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

**Validaciones:**
- Verificar que rutas existen con `os.path.exists()`
- Validar extensiones (.exe para emulador, .gba para ROM)

---

### FASE 2: Lanzador de Múltiples Ventanas
**Estado:** ⏸️ Pendiente

**Objetivo:** Lanzar N instancias del emulador y posicionarlas en cuadrícula.

**Archivo:** `bot/core/window_manager.py`

**Funciones principales:**
```python
def launch_and_position_windows(emulator_path, rom_path, num_windows):
    """
    Lanza num_windows instancias y las posiciona en cuadrícula.

    Returns:
        list: Lista de regiones [(x, y, w, h), ...]
    """
    processes = []

    # 1. Lanzar instancias con subprocess.Popen
    for i in range(num_windows):
        proc = subprocess.Popen([emulator_path, rom_path])
        processes.append(proc)
        time.sleep(1)  # Esperar entre lanzamientos

    # 2. Esperar a que todas las ventanas abran
    windows = wait_for_windows(num_windows, timeout=30)

    # 3. Calcular cuadrícula óptima
    grid = calculate_grid(num_windows, screen_width, screen_height)

    # 4. Posicionar cada ventana
    regions = []
    for i, window in enumerate(windows):
        x, y, w, h = grid[i]
        window.resizeTo(w, h)
        window.moveTo(x, y)
        regions.append((x, y, w, h))

    return regions

def wait_for_windows(expected_count, timeout=30):
    """Espera hasta que se detecten todas las ventanas"""
    # Implementar con pygetwindow.getWindowsWithTitle()

def calculate_grid(num_windows, screen_w, screen_h):
    """Calcula posiciones de cuadrícula óptima"""
    # Ejemplos:
    # 4 ventanas = 2x2
    # 6 ventanas = 3x2
    # 8 ventanas = 4x2
```

**Cuadrículas sugeridas (1920x1080):**
```
1 ventana:  1x1 (960x720 c/u)
2 ventanas: 2x1 (960x720 c/u)
4 ventanas: 2x2 (480x540 c/u)
6 ventanas: 3x2 (640x360 c/u)
8 ventanas: 4x2 (480x360 c/u)
```

---

### FASE 3: Herramienta de Captura de Píxeles
**Estado:** ⏸️ Pendiente

**Objetivo:** Tool para poblar `pokemon_db.json` de forma sencilla.

**Archivo:** `setup_tool.py` (raíz del proyecto)

**Funcionalidad:**
```python
# Uso:
# python setup_tool.py --pokemon Treecko --window 0
# python setup_tool.py --test Treecko  # Modo test (no guarda)

def capture_pixels(pokemon_name, window_id):
    """
    Guía interactiva para capturar píxeles:
    1. Pide nombre del Pokémon
    2. Pide número de ventana (0-7)
    3. Guía al usuario para posicionar mouse
    4. Captura posición relativa y color RGB
    5. Permite capturar múltiples píxeles
    6. Guarda en pokemon_db.json
    """

def test_detection(pokemon_name, regions):
    """
    Modo test: verifica detección sin guardar
    Muestra píxeles capturados vs esperados
    """
```

**Estructura de pokemon_db.json:**
```json
{
  "Treecko": [
    {
      "x_rel": 150,
      "y_rel": 210,
      "color": [45, 180, 150],
      "name": "cabeza"
    },
    {
      "x_rel": 155,
      "y_rel": 215,
      "color": [60, 190, 160],
      "name": "cuerpo"
    },
    {
      "x_rel": 148,
      "y_rel": 212,
      "color": [30, 170, 140],
      "name": "cola"
    }
  ],
  "Torchic": [
    {
      "x_rel": 152,
      "y_rel": 208,
      "color": [255, 165, 0],
      "name": "pico"
    }
  ]
}
```

**Recomendación:** Capturar 3-5 píxeles por Pokémon para mayor precisión.

---

### FASE 4: Núcleo del Bot

#### FASE 4A: Controles
**Estado:** ✅ Parcialmente implementado (bot/core/control.py)

**Mejoras necesarias:**
```python
# bot/core/controls.py

import time
import pyautogui

# Configuración de teclas (ya tienes esto)
KEY_BINDINGS = {
    'A': 'l',
    'B': 'k',
    'Start': 'e',
    'Select': 'r',
    'Up': 'w',
    'Down': 's',
    'Left': 'a',
    'Right': 'd'
}

def press_a(delay=0.3):
    """Presiona A en TODAS las ventanas"""
    pyautogui.press(KEY_BINDINGS['A'])
    time.sleep(delay)

def press_b(delay=0.3):
    """Presiona B en TODAS las ventanas"""
    pyautogui.press(KEY_BINDINGS['B'])
    time.sleep(delay)

def soft_reset():
    """Soft Reset en TODAS las ventanas"""
    # Tu código actual está correcto
    keys = ['l', 'k', 'e', 'r']
    for key in keys:
        pyautogui.keyDown(key)
    time.sleep(0.2)
    for key in reversed(keys):
        pyautogui.keyUp(key)

def press_sequence(keys, delay=0.3):
    """Presiona secuencia de teclas"""
    for key in keys:
        pyautogui.press(key)
        time.sleep(delay)

def run_from_battle():
    """Huye de batalla (para caza de salvajes)"""
    # Implementar según juego específico
    pass
```

**IMPORTANTE:** No necesitas parámetro `window` o `region`. Los controles son GLOBALES.

---

#### FASE 4B: Detector de Colores
**Estado:** ⏸️ Pendiente (bot/core/detector.py está vacío)

**Implementación:**
```python
# bot/core/detector.py

import json
import pyautogui

def load_pokemon_data(pokemon_name):
    """Carga datos de pokemon_db.json"""
    with open('bot/data/pokemon_db.json', 'r', encoding='utf-8') as f:
        db = json.load(f)

    if pokemon_name not in db:
        raise ValueError(f"Pokémon '{pokemon_name}' no encontrado en DB")

    return db[pokemon_name]

def is_shiny(pokemon_name, region, tolerance=5):
    """
    Detecta si hay shiny en UNA región específica.

    Args:
        pokemon_name: Nombre del Pokémon
        region: (x, y, w, h) de la ventana
        tolerance: Tolerancia RGB (default: 5)

    Returns:
        bool: True si TODOS los píxeles coinciden
    """
    pixels_data = load_pokemon_data(pokemon_name)
    x_region, y_region, w, h = region

    for pixel_info in pixels_data:
        # Calcular coordenada absoluta
        abs_x = x_region + pixel_info['x_rel']
        abs_y = y_region + pixel_info['y_rel']

        # Capturar color actual
        actual_color = pyautogui.pixel(abs_x, abs_y)
        expected_color = tuple(pixel_info['color'])

        # Comparar con tolerancia
        if not colors_match(actual_color, expected_color, tolerance):
            return False

    return True

def colors_match(color1, color2, tolerance=5):
    """
    Compara dos colores RGB con tolerancia.

    Ejemplo:
        (100, 150, 200) vs (102, 148, 203) con tolerance=5 → True
    """
    return all(abs(c1 - c2) <= tolerance for c1, c2 in zip(color1, color2))

def check_all_regions(pokemon_name, regions, tolerance=5):
    """
    Chequea TODAS las regiones (ventanas).

    Args:
        pokemon_name: Nombre del Pokémon
        regions: Lista de tuplas [(x,y,w,h), ...]
        tolerance: Tolerancia RGB

    Returns:
        list: Índices de ventanas que tienen shiny
              Ej: [0, 3, 7] significa ventanas 0, 3 y 7 tienen shiny
    """
    shiny_found = []

    for i, region in enumerate(regions):
        if is_shiny(pokemon_name, region, tolerance):
            shiny_found.append(i)

    return shiny_found
```

---

#### FASE 4C: Sistema de Notificaciones
**Estado:** ⏸️ Pendiente

**Archivo:** `bot/core/notifier.py`

```python
import pyautogui
import time
from datetime import datetime

def notify_shiny(pokemon_name, window_ids, regions):
    """
    Notifica cuando se encuentra un shiny.

    Args:
        pokemon_name: Nombre del Pokémon
        window_ids: Lista de IDs de ventanas con shiny
        regions: Lista completa de regiones
    """
    # 1. Screenshot de cada ventana con shiny
    for wid in window_ids:
        take_screenshot(regions[wid], f"shiny_{pokemon_name}_window{wid}.png")

    # 2. Sonido (opcional)
    # winsound.Beep(1000, 500)  # Windows

    # 3. Mostrar mensaje
    print("\n" + "="*50)
    print("🌟 ¡SHINY ENCONTRADO! 🌟")
    print(f"Pokémon: {pokemon_name}")
    print(f"Ventana(s): {window_ids}")
    print(f"Hora: {datetime.now().strftime('%H:%M:%S')}")
    print("="*50 + "\n")

def take_screenshot(region, filename):
    """Toma screenshot de una región"""
    x, y, w, h = region
    screenshot = pyautogui.screenshot(region=(x, y, w, h))

    # Crear carpeta screenshots si no existe
    import os
    os.makedirs('screenshots', exist_ok=True)

    filepath = f"screenshots/{filename}"
    screenshot.save(filepath)
    print(f"Screenshot guardado: {filepath}")
```

---

#### FASE 4D: Sistema de Logging
**Estado:** ⏸️ Pendiente

**Archivo:** `bot/utils/logger.py`

```python
import json
from datetime import datetime

class Logger:
    def __init__(self, log_file="hunt_log.json"):
        self.log_file = log_file
        self.session_start = datetime.now()

    def log_shiny(self, pokemon_name, attempts, elapsed_time):
        """Registra un shiny encontrado"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "pokemon": pokemon_name,
            "attempts": attempts,
            "time_seconds": elapsed_time,
            "odds": f"1/{attempts}"
        }
        self._append_log(entry)

    def log_session_end(self, total_attempts, elapsed_time):
        """Registra fin de sesión"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "event": "session_end",
            "total_attempts": total_attempts,
            "duration_minutes": elapsed_time / 60,
            "rate_per_hour": total_attempts / (elapsed_time / 3600)
        }
        self._append_log(entry)

    def _append_log(self, entry):
        """Añade entrada al log"""
        try:
            with open(self.log_file, 'r') as f:
                logs = json.load(f)
        except FileNotFoundError:
            logs = []

        logs.append(entry)

        with open(self.log_file, 'w') as f:
            json.dump(logs, f, indent=2)
```

---

### FASE 5: Estrategias de Caza

#### FASE 5A: Caza de Iniciales
**Estado:** ⏸️ Pendiente (bot/strategies/starter_hunt.py)

**Implementación:**
```python
# bot/strategies/starter_hunt.py

import time
from bot.core import controls, detector
from bot.core.notifier import notify_shiny
from bot.utils.logger import Logger

def start_hunt(regions, pokemon_name, config):
    """
    Estrategia de caza de Pokémon iniciales.

    Flujo:
    1. Presionar A x3 para avanzar diálogos
    2. Esperar a que aparezca el Pokémon
    3. Chequear color en TODAS las regiones
    4. Si hay shiny → notificar y pausar
    5. Si no → Soft Reset y repetir

    Args:
        regions: Lista de tuplas [(x,y,w,h), ...]
        pokemon_name: "Treecko", "Torchic" o "Mudkip"
        config: Diccionario de configuración
    """
    logger = Logger()
    attempts = 0
    start_time = time.time()

    timings = config['timings']
    tolerance = config['color_tolerance']

    print(f"\n{'='*60}")
    print(f"  Iniciando Caza de Iniciales: {pokemon_name}")
    print(f"  Ventanas: {len(regions)}")
    print(f"  Tolerancia de color: ±{tolerance} RGB")
    print(f"{'='*60}\n")

    try:
        while True:
            attempts += 1

            # 1. Avanzar diálogos (afecta TODAS las ventanas)
            controls.press_a(timings['after_press'])
            controls.press_a(timings['after_press'])
            controls.press_a(timings['after_press'])

            # 2. Esperar a que aparezca el Pokémon
            time.sleep(timings['battle_start_wait'])

            # 3. Esperar un poco más para asegurar que se vea bien
            time.sleep(timings['check_shiny_wait'])

            # 4. Chequear TODAS las regiones
            shiny_windows = detector.check_all_regions(
                pokemon_name,
                regions,
                tolerance
            )

            # 5. Si encontró shiny en alguna ventana
            if shiny_windows:
                print(f"\n{'='*60}")
                print(f"  🌟 ¡SHINY ENCONTRADO EN {len(shiny_windows)} VENTANA(S)! 🌟")
                print(f"  Pokémon: {pokemon_name}")
                print(f"  Ventana(s): {shiny_windows}")
                print(f"  Intentos: {attempts}")
                print(f"  Tiempo: {(time.time() - start_time)/60:.1f} minutos")
                print(f"{'='*60}\n")

                # Notificar y guardar screenshot
                notify_shiny(pokemon_name, shiny_windows, regions)

                # Log
                logger.log_shiny(pokemon_name, attempts, time.time() - start_time)

                # Pausar para que usuario maneje manualmente
                input("\nPresiona Enter para continuar buscando (o Ctrl+C para salir)...")

            # 6. Si no es shiny, resetear (afecta TODAS las ventanas)
            controls.soft_reset()
            time.sleep(timings['soft_reset_wait'])

            # 7. Log progreso cada 100 intentos
            if attempts % 100 == 0:
                elapsed = time.time() - start_time
                rate = attempts / (elapsed / 3600)  # intentos/hora
                print(f"[{attempts:5d}] Tiempo: {elapsed/60:6.1f}min | Rate: {rate:.1f}/h")

    except KeyboardInterrupt:
        elapsed = time.time() - start_time
        print(f"\n\n{'='*60}")
        print(f"  Caza detenida por el usuario")
        print(f"  Total intentos: {attempts}")
        print(f"  Tiempo total: {elapsed/60:.1f} minutos")
        print(f"  Rate: {attempts/(elapsed/3600):.1f} intentos/hora")
        print(f"{'='*60}\n")
        logger.log_session_end(attempts, elapsed)
```

---

#### FASE 5B: Caza de Salvajes
**Estado:** ⏸️ Pendiente (bot/strategies/wild_hunt.py)

**Flujo:**
```python
# bot/strategies/wild_hunt.py

def start_hunt(regions, pokemon_list, config):
    """
    Estrategia de caza de Pokémon salvajes.

    Flujo:
    1. Caminar en hierba (presionar direcciones)
    2. Esperar encuentro aleatorio
    3. Chequear color para CADA Pokémon de la lista
    4. Si hay shiny → notificar
    5. Si no → Huir de batalla

    Args:
        regions: Lista de regiones
        pokemon_list: Lista de Pokémon posibles en la ruta
                      Ej: ["Poochyena", "Zigzagoon", "Wurmple"]
        config: Configuración
    """
    # Implementación similar a starter_hunt
    # pero con:
    # - controls.press_sequence(['w', 'w', 's', 's']) para caminar
    # - detector.check_all_regions para cada Pokémon de la lista
    # - controls.run_from_battle() en lugar de soft_reset
```

---

#### FASE 5C: Caza de Estáticos
**Estado:** ⏸️ Pendiente (bot/strategies/static_hunt.py)

**Flujo:**
```python
# bot/strategies/static_hunt.py

def start_hunt(regions, pokemon_name, config):
    """
    Estrategia de caza de Pokémon estáticos.

    Flujo:
    1. Presionar A para interactuar
    2. Esperar batalla
    3. Chequear color
    4. Si no es shiny → Soft Reset

    Similar a starter_hunt pero con:
    - Menos presiones de A (solo 1-2)
    - Timings diferentes
    """
```

---

### FASE 6: Orquestador Principal
**Estado:** ⏸️ Pendiente (main.py está vacío)

**Implementación:**
```python
# main.py

import sys
from bot.utils.setup_gui import check_or_create_config
from bot.core.window_manager import launch_and_position_windows
from bot.strategies import starter_hunt, wild_hunt, static_hunt

def main():
    print("\n" + "="*60)
    print("  Bot Multi-Instancia de Caza Shiny")
    print("  Para Pokémon GBA (Visual Boy Advance)")
    print("="*60 + "\n")

    # 1. Verificar/crear configuración
    print("Verificando configuración...")
    config = check_or_create_config()
    print("✓ Configuración cargada\n")

    # 2. Preguntar cantidad de ventanas
    while True:
        try:
            num_windows = int(input("¿Cuántos emuladores deseas ejecutar? (1-8): "))
            if 1 <= num_windows <= 8:
                break
            print("⚠ Número debe estar entre 1 y 8\n")
        except ValueError:
            print("⚠ Por favor ingresa un número válido\n")

    # 3. Lanzar y posicionar ventanas
    print(f"\nLanzando {num_windows} ventanas del emulador...")
    print("(Esto puede tardar unos segundos...)\n")

    try:
        regions = launch_and_position_windows(
            config['emulator_path'],
            config['rom_path'],
            num_windows
        )
        print(f"✓ {len(regions)} ventanas posicionadas correctamente\n")
    except Exception as e:
        print(f"❌ Error al lanzar ventanas: {e}")
        sys.exit(1)

    # 4. Seleccionar estrategia
    print("="*60)
    print("  Estrategias Disponibles:")
    print("="*60)
    print("  1. Iniciales (Treecko, Torchic, Mudkip)")
    print("  2. Salvajes (Pokémon de rutas)")
    print("  3. Estáticos (Legendarios, regalos)")
    print("="*60 + "\n")

    strategy = input("Selecciona estrategia (1/2/3): ").strip()

    # 5. Pedir Pokémon a buscar
    if strategy == "1":
        pokemon = input("Nombre del inicial (Treecko/Torchic/Mudkip): ").strip()
    elif strategy == "2":
        pokemon_input = input("Pokémon de la ruta (separados por coma): ").strip()
        pokemon = [p.strip() for p in pokemon_input.split(',')]
    elif strategy == "3":
        pokemon = input("Nombre del Pokémon estático: ").strip()
    else:
        print("❌ Estrategia inválida")
        sys.exit(1)

    # 6. Confirmar antes de iniciar
    print(f"\n{'='*60}")
    print(f"  Configuración de Caza:")
    print(f"{'='*60}")
    print(f"  Estrategia: {['', 'Iniciales', 'Salvajes', 'Estáticos'][int(strategy)]}")
    print(f"  Pokémon: {pokemon}")
    print(f"  Ventanas: {num_windows}")
    print(f"{'='*60}")
    input("\nPresiona Enter para iniciar la caza (o Ctrl+C para cancelar)...")

    # 7. Ejecutar estrategia
    try:
        if strategy == "1":
            starter_hunt.start_hunt(regions, pokemon, config)
        elif strategy == "2":
            wild_hunt.start_hunt(regions, pokemon, config)
        elif strategy == "3":
            static_hunt.start_hunt(regions, pokemon, config)

    except KeyboardInterrupt:
        print("\n\n✓ Bot detenido por el usuario")
    except Exception as e:
        print(f"\n\n❌ Error inesperado: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
```

---

## Estructura de Archivos Final

```
botPokemon/
├── config.json                         # Configuración global (generado)
├── hunt_log.json                       # Log de sesiones (generado)
├── main.py                             # Orquestador principal
├── setup_tool.py                       # Herramienta de captura de píxeles
├── requirements.txt                    # Dependencias
├── PLAN_DESARROLLO.md                  # Este documento
│
├── screenshots/                        # Screenshots de shinies (generado)
│   └── shiny_Treecko_window0.png
│
└── bot/
    ├── __init__.py
    │
    ├── core/
    │   ├── __init__.py
    │   ├── controls.py                 # Funciones de control (GLOBAL)
    │   ├── detector.py                 # Detección de colores (POR REGIÓN)
    │   ├── window_manager.py           # Gestión de ventanas
    │   └── notifier.py                 # Notificaciones y screenshots
    │
    ├── strategies/
    │   ├── __init__.py
    │   ├── starter_hunt.py             # Caza de iniciales
    │   ├── wild_hunt.py                # Caza de salvajes
    │   └── static_hunt.py              # Caza de estáticos
    │
    ├── utils/
    │   ├── __init__.py
    │   ├── setup_gui.py                # Setup inicial con GUI
    │   └── logger.py                   # Sistema de logging
    │
    └── data/
        ├── __init__.py
        └── pokemon_db.json             # Base de datos de sprites
```

---

## Orden de Implementación Recomendado

### Sprint 1: Fundamentos
- [x] FASE 0: Documentación
- [ ] FASE 1: Sistema de configuración (`setup_gui.py`, `config.json`)
- [ ] FASE 2: Lanzador de ventanas (`window_manager.py`)

### Sprint 2: Detección
- [ ] FASE 3: Setup Tool (`setup_tool.py`)
- [ ] FASE 4B: Detector (`detector.py`)
- [ ] FASE 4A: Mejorar controles (`controls.py`)

### Sprint 3: Primera Estrategia
- [ ] FASE 4C: Notificaciones (`notifier.py`)
- [ ] FASE 4D: Logging (`logger.py`)
- [ ] FASE 5A: Caza de iniciales (`starter_hunt.py`)
- [ ] FASE 6: Orquestador básico (`main.py`)

### Sprint 4: Completar
- [ ] FASE 5B: Caza de salvajes
- [ ] FASE 5C: Caza de estáticos
- [ ] Testing y refinamiento
- [ ] Documentación de usuario

---

## Configuración del Proyecto

### Respuestas del Usuario:
1. **Emulador:** VisualBoyAdvance-M (VBA-M)
   - Input compartido: Ya configurado en los controles

2. **Juego:** Pokémon Ruby
   - Iniciales disponibles: Treecko, Torchic, Mudkip

3. **Primera caza:** Pokémon Iniciales
   - Empezaremos capturando píxeles de los 3 iniciales

4. **Resolución:** Pendiente de confirmar
   - Se calculará cuadrícula automáticamente

---

## Notas Técnicas Importantes

### Input Compartido
- ✅ **Control:** Un comando afecta TODAS las ventanas
- ✅ **Detección:** Se revisa cada ventana individualmente
- ✅ **No necesitas:** Activar ventanas ni threading complejo

### Tolerancia de Color
```python
# RGB exacto: [100, 150, 200]
# Con tolerance=5, acepta:
# [95-105, 145-155, 195-205]
```

### Sincronización
- Las ventanas pueden desincronizarse por RNG
- Implementar verificación de estado (opcional pero recomendado)

### Performance
- 8 ventanas = 8x más rápido encontrar shiny
- Rate típico: 100-200 resets/hora por ventana
- Con 8 ventanas: 800-1600 resets/hora total

---

## Estado Actual: ⏸️ READY TO START

**Siguiente paso:** Implementar FASE 1 (Sistema de Configuración)

**Comando para continuar:**
```bash
# Cuando quieras continuar, di:
"Continúa con la Fase 1"
# o
"Continúa donde quedamos según PLAN_DESARROLLO.md"
```

---

## Changelog

- **2025-11-14:** Plan inicial creado
  - Arquitectura definida para modo input compartido
  - 6 fases identificadas
  - Problemas críticos documentados
