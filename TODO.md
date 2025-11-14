# TODO - Tareas Pendientes

## Estado del Proyecto: PLANIFICACIÓN COMPLETA ✅

El proyecto está completamente planificado y listo para implementación.

---

## Sprint 1: Fundamentos del Sistema

### FASE 1: Sistema de Configuración
- [ ] Crear `bot/utils/setup_gui.py`
  - [ ] Función `check_or_create_config()`
  - [ ] GUI con tkinter para seleccionar emulador
  - [ ] GUI para seleccionar ROM
  - [ ] Validación de rutas con `os.path.exists()`
  - [ ] Generación de `config.json`

- [ ] Definir estructura de `config.json`
  - [ ] Ruta del emulador (emulator_path)
  - [ ] Ruta de la ROM (rom_path)
  - [ ] Key bindings (ya definidos en control.py)
  - [ ] Timings configurables
  - [ ] Tolerancia de color

**Archivos:** `bot/utils/setup_gui.py`, `config.json` (auto-generado)

---

### FASE 2: Lanzador Multi-Instancia
- [ ] Crear `bot/core/window_manager.py`
  - [ ] Función `launch_and_position_windows()`
  - [ ] Lanzar N instancias con `subprocess.Popen`
  - [ ] Función `wait_for_windows()` con timeout
  - [ ] Función `calculate_grid()` para cuadrícula óptima
  - [ ] Posicionar ventanas con `pygetwindow`
  - [ ] Retornar lista de regiones `[(x,y,w,h), ...]`

**Archivos:** `bot/core/window_manager.py`

**Nota:** Calcular cuadrículas para 1-8 ventanas automáticamente

---

## Sprint 2: Detección de Colores

### FASE 3: Setup Tool (Captura de Píxeles)
- [ ] Crear `setup_tool.py` en la raíz
  - [ ] Modo captura: `--pokemon Treecko --window 0`
  - [ ] Modo test: `--test Treecko`
  - [ ] Guía interactiva para posicionar mouse
  - [ ] Captura de coordenadas relativas
  - [ ] Captura de color RGB con `pyautogui.pixel()`
  - [ ] Permitir múltiples píxeles por Pokémon
  - [ ] Guardar en `bot/data/pokemon_db.json`
  - [ ] Preview del color capturado

**Archivos:** `setup_tool.py`, `bot/data/pokemon_db.json`

**Primera tarea:** Capturar píxeles de Treecko, Torchic y Mudkip (Pokémon Ruby)

---

### FASE 4A: Mejorar Controles
- [ ] Refactorizar `bot/core/control.py`
  - [ ] Convertir funciones a usar diccionario KEY_BINDINGS
  - [ ] Añadir parámetro `delay` configurable
  - [ ] Función `press_sequence(keys, delay)`
  - [ ] Implementar `run_from_battle()` para salvajes
  - [ ] Documentar que controles son GLOBALES (afectan todas las ventanas)

**Archivos:** `bot/core/control.py` (ya existe, mejorar)

---

### FASE 4B: Detector de Colores
- [ ] Crear `bot/core/detector.py`
  - [ ] Función `load_pokemon_data(pokemon_name)`
  - [ ] Función `colors_match(color1, color2, tolerance)`
  - [ ] Función `is_shiny(pokemon_name, region, tolerance)`
  - [ ] Función `check_all_regions(pokemon_name, regions, tolerance)`
  - [ ] Sistema de logging de detección (debug)

**Archivos:** `bot/core/detector.py` (actualmente `DetectarColores.py` vacío, renombrar)

**Característica clave:** Tolerancia de color ±5 RGB

---

## Sprint 3: Primera Estrategia Funcional

### FASE 4C: Sistema de Notificaciones
- [ ] Crear `bot/core/notifier.py`
  - [ ] Función `notify_shiny(pokemon_name, window_ids, regions)`
  - [ ] Función `take_screenshot(region, filename)`
  - [ ] Crear carpeta `screenshots/` automáticamente
  - [ ] Sonido de alerta (opcional, Windows: winsound)
  - [ ] Mensaje formateado en consola

**Archivos:** `bot/core/notifier.py`

---

### FASE 4D: Sistema de Logging
- [ ] Crear `bot/utils/logger.py`
  - [ ] Clase `Logger`
  - [ ] Método `log_shiny()`
  - [ ] Método `log_session_end()`
  - [ ] Guardar en `hunt_log.json`
  - [ ] Estadísticas: intentos, tiempo, rate/hora

**Archivos:** `bot/utils/logger.py`, `hunt_log.json` (auto-generado)

---

### FASE 5A: Estrategia de Iniciales
- [ ] Crear `bot/strategies/starter_hunt.py`
  - [ ] Función `start_hunt(regions, pokemon_name, config)`
  - [ ] Bucle principal de caza
  - [ ] Secuencia de presiones de A
  - [ ] Espera con timings configurables
  - [ ] Llamada a `check_all_regions()`
  - [ ] Manejo de shiny encontrado
  - [ ] Soft reset si no es shiny
  - [ ] Contador de intentos
  - [ ] Estadísticas cada 100 intentos
  - [ ] Manejo de `KeyboardInterrupt`

**Archivos:** `bot/strategies/starter_hunt.py` (actualmente `pokemonIniciales.py` vacío, renombrar)

**Pokémon para testear:** Treecko (Pokémon Ruby)

---

### FASE 6: Orquestador Principal
- [ ] Crear `main.py` completo
  - [ ] Importar módulos necesarios
  - [ ] Llamar a `check_or_create_config()`
  - [ ] Preguntar cantidad de ventanas (1-8)
  - [ ] Llamar a `launch_and_position_windows()`
  - [ ] Menú de selección de estrategias
  - [ ] Input del Pokémon a buscar
  - [ ] Confirmación antes de iniciar
  - [ ] Ejecutar estrategia seleccionada
  - [ ] Manejo de excepciones
  - [ ] Mensaje de finalización

**Archivos:** `main.py` (actualmente vacío)

---

## Sprint 4: Completar Estrategias

### FASE 5B: Estrategia de Salvajes
- [ ] Crear `bot/strategies/wild_hunt.py`
  - [ ] Similar a starter_hunt pero:
  - [ ] Caminar en hierba (secuencia de teclas)
  - [ ] Detectar encuentro aleatorio
  - [ ] Chequear lista de Pokémon posibles
  - [ ] Huir de batalla en lugar de reset

**Archivos:** `bot/strategies/wild_hunt.py` (renombrar `pokemonSalvajes.py`)

---

### FASE 5C: Estrategia de Estáticos
- [ ] Crear `bot/strategies/static_hunt.py`
  - [ ] Similar a starter_hunt pero:
  - [ ] Menos presiones de A (1-2)
  - [ ] Timings diferentes
  - [ ] Soft reset igual que iniciales

**Archivos:** `bot/strategies/static_hunt.py` (renombrar `pokemonEstaticos.py`)

---

## Testing y Refinamiento

### Testing Básico
- [ ] Probar configuración inicial (GUI)
- [ ] Probar lanzamiento de 1 ventana
- [ ] Probar lanzamiento de 4 ventanas
- [ ] Probar lanzamiento de 8 ventanas
- [ ] Probar setup_tool (captura de píxeles)
- [ ] Probar detección con Treecko
- [ ] Probar estrategia de iniciales completa

### Testing Avanzado
- [ ] Verificar tolerancia de color en diferentes ventanas
- [ ] Probar con velocidad turbo del emulador
- [ ] Ajustar timings según necesidad
- [ ] Verificar screenshots se guardan correctamente
- [ ] Verificar logs se generan correctamente

---

## Features Adicionales (Futuro)

### Mejoras de Detección
- [ ] Sistema de detección de desincronización
- [ ] Verificación de estado del juego (menú/overworld/batalla)
- [ ] Auto-calibración de timings

### Mejoras de UX
- [ ] Dashboard en tiempo real con `rich`
- [ ] Gráficos de estadísticas
- [ ] Configuración de hotkeys para pausar/reanudar
- [ ] Modo "dry-run" para testear sin ROM

### Soporte Multi-Juego
- [ ] Pokémon Esmeralda
- [ ] Pokémon Rojo Fuego
- [ ] Pokémon Verde Hoja
- [ ] Pokémon Zafiro

### Multi-Plataforma
- [ ] Soporte para macOS
- [ ] Soporte para Linux
- [ ] Adaptación para otros emuladores (mGBA)

---

## Archivos a Renombrar

Antes de empezar la implementación:

```bash
# Renombrar para seguir convención snake_case
mv bot/core/DetectarColores.py bot/core/detector.py
mv bot/strategies/pokemonIniciales.py bot/strategies/starter_hunt.py
mv bot/strategies/pokemonSalvajes.py bot/strategies/wild_hunt.py
mv bot/strategies/pokemonEstaticos.py bot/strategies/static_hunt.py
```

---

## Archivos que Faltan Crear

```
bot/core/window_manager.py
bot/core/notifier.py
bot/utils/logger.py
setup_tool.py
```

---

## Comandos Útiles

### Activar entorno virtual
```bash
venv\Scripts\activate  # Windows
```

### Ejecutar bot
```bash
python main.py
```

### Capturar píxeles
```bash
python setup_tool.py --pokemon Treecko --window 0
```

### Testear detección
```bash
python setup_tool.py --test Treecko
```

---

## Notas Importantes

1. **Input Compartido**: Todas las ventanas reciben el mismo comando
2. **Detección Individual**: Cada ventana se analiza por separado
3. **Tolerancia de Color**: ±5 RGB por defecto (configurable)
4. **Screenshots**: Se crean automáticamente en `screenshots/`
5. **Logs**: Se guardan automáticamente en `hunt_log.json`

---

## Progreso Actual

- [x] Planificación completa
- [x] README.md creado
- [x] PLAN_DESARROLLO.md creado
- [x] .gitignore configurado
- [x] requirements.txt con dependencias
- [x] Estructura de carpetas básica
- [ ] Implementación pendiente

**Próximo paso:** Sprint 1 - FASE 1 (Sistema de Configuración)

---

## Para Continuar Después del Viaje

1. Lee `PLAN_DESARROLLO.md` para refrescar la arquitectura
2. Revisa este `TODO.md` para ver qué implementar
3. Empieza con **Sprint 1 - FASE 1**
4. Avanza linealmente fase por fase

**Comando sugerido para reanudar:**
```
"Continúa con la Fase 1 del PLAN_DESARROLLO.md - Sistema de Configuración"
```

Buen viaje!
