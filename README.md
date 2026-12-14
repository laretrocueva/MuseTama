# MuseTama 🕹️

Una mascota virtual retro para Windows, al estilo de las consolas portátiles de
los 90: carcasa lila, pantalla LCD verde y una criatura pixel-art dibujada por
código, sin imágenes externas. Un proyecto de **La Retro Cueva**.

> Estado: primera versión de prueba (0.1.0), lista para publicar en GitHub.

## Qué hace

- Empieza como un **huevo** que eclosiona a los pocos minutos y evoluciona:
  **bebé → niño → adulto**, creciendo en pantalla en cada etapa.
- Cuatro necesidades que cuidar (0-100): **hambre, felicidad, energía e
  higiene**, con barras de estado y mensajes que te dicen qué necesita.
- Acciones: **alimentar, jugar, dormir/despertar y limpiar**.
- Animación sencilla: rebota, parpadea, sonríe o se pone serio según su
  felicidad, duerme con sus «Z z z» y se ensucia si no lo bañas.
- Nombre editable: ponle el que quieras.
- El tiempo pasa mientras está abierto **y también mientras está cerrado**:
  al reabrirlo, tu mascota habrá crecido y tendrá más hambre o sueño según
  las horas que hayan pasado (con un tope de una semana, para que volver de
  vacaciones no sea un drama). Nunca muere.
- Guardado automático cada pocos segundos y al cerrar.

## Descargar el .exe

Cuando el repositorio esté publicado en GitHub:

1. **Releases** (recomendado): en la página del repositorio, entra en
   *Releases* y descarga `MuseTama.exe` de la última versión. Las releases se
   crean automáticamente al publicar una etiqueta tipo `v0.1.0`.
2. **Actions**: cada compilación deja el ejecutable como artefacto
   `MuseTama-windows` en la pestaña *Actions* del repositorio.

No necesita instalación: descargas el `.exe`, doble clic y a cuidarlo.
Windows SmartScreen puede avisar de que es una aplicación no firmada; es
normal en proyectos pequeños de código abierto.

## Ejecutarlo desde el código (Windows)

Solo necesitas Python 3.10 o superior (Tkinter viene incluido):

```powershell
git clone <url-del-repositorio>
cd MuseTama
python main.py
```

Sin dependencias externas: solo la biblioteca estándar.

## Compilar el .exe tú mismo

```powershell
pip install pyinstaller
pyinstaller --onefile --windowed --name MuseTama main.py
```

El ejecutable queda en `dist\MuseTama.exe`. Es exactamente lo mismo que hace
el workflow de GitHub Actions (`.github/workflows/build-windows.yml`) en cada
push a `main`, y al publicar un tag `v*` adjunta el `.exe` a una release.

## Controles

| Acción | Qué hace |
| --- | --- |
| 🍎 Alimentar | Sube el hambre (y un poco la felicidad) |
| 🎮 Jugar | Sube la felicidad, gasta energía |
| 🌙 Dormir / ☀️ Despertar | Recupera energía mientras duerme |
| 🫧 Limpiar | Sube la higiene |
| Nombre + Enter | Cambia el nombre de tu mascota |

## Dónde guarda los datos

En Windows: `%APPDATA%\MuseTama\save.json`
(por ejemplo, `C:\Users\TuUsuario\AppData\Roaming\MuseTama\save.json`).

Borra ese archivo si quieres empezar de cero con un huevo nuevo.
En Linux/macOS (para pruebas) usa `~/.local/share/MuseTama/save.json`.

## Desarrollo

La lógica del juego está separada de la interfaz para poder probarla sin
pantalla:

```
MuseTama/
├── main.py                  # punto de entrada
├── musetama/
│   ├── game.py              # lógica: necesidades, evolución, guardado
│   └── app.py               # interfaz Tkinter y dibujo pixel-art
├── tests/
│   └── test_game.py         # tests con unittest
└── .github/workflows/
    └── build-windows.yml    # compila el .exe en windows-latest
```

Ejecutar los tests:

```powershell
python -m unittest discover -s tests -v
```

## Licencia

Proyecto de prueba de La Retro Cueva. Úsalo, modifícalo y comparte tu
mascota como quieras.
