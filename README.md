<div align="center">

# MuseTama by Plodi — Mascota Virtual Homebrew para Windows

**Una mascota virtual pixel-art estilo consola portátil de los 90 que vive en tu Windows: nace de un huevo, evoluciona con tus cuidados y sigue creciendo aunque cierres el juego.**

[![Releases](https://img.shields.io/github/v/release/laretrocueva/MuseTama?style=for-the-badge&color=00E676)](https://github.com/laretrocueva/MuseTama/releases/latest)
[![Windows](https://img.shields.io/badge/Windows-EXE-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/laretrocueva/MuseTama/releases/latest)
[![Python](https://img.shields.io/badge/Python-Tkinter-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://github.com/laretrocueva/MuseTama)
[![Homebrew](https://img.shields.io/badge/Homebrew-100%25%20Original-FF6B35?style=for-the-badge)](https://github.com/laretrocueva/MuseTama)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

[**Descargar Última Release (Windows EXE)**](https://github.com/laretrocueva/MuseTama/releases/latest) · [**Código Fuente**](https://github.com/laretrocueva/MuseTama)

</div>

> 🤖 *Este juego homebrew ha sido creado con **Muse**, el agente personal de Meta AI, en colaboración con Plodi (La Retro Cueva). Muse diseñó y programó la mascota, su lógica de crianza y su interfaz retro a partir de una idea sencilla: «créame un tamagotchi para Windows». Un experimento de creación humano + IA, 100% original, gratuito y sin anuncios.*

---

## 🌟 Características principales

### 🥚 Evolución en 4 Etapas
Empieza como un **huevo** que eclosiona a los pocos minutos y crece en pantalla con cada etapa:

1. **Huevo** — Esperando a nacer…
2. **Bebé** — Pequeño, curioso y siempre con hambre.
3. **Niño** — Más grande, más activo y con más personalidad.
4. **Adulto** — La forma final de tu compañero de escritorio.

### 🍎 Cuidados y Necesidades
Cuatro barras de estado (0–100) que deberás mantener en equilibrio:

| Necesidad | Cómo cuidarla |
| :--- | :--- |
| **Hambre** | Aliméntalo para que no pase hambre. |
| **Felicidad** | Juega con él para mantenerlo contento. |
| **Energía** | Déjalo dormir para recuperar fuerzas. |
| **Higiene** | Límpialo cuando se ensucie. |

La mascota te avisa con mensajes de estado de lo que necesita en cada momento.

### 🎮 Acciones y Animación Pixel-Art
- **Alimentar, jugar, dormir/despertar y limpiar** con un solo clic.
- Criatura **pixel-art dibujada por código**, sin imágenes externas: rebota, parpadea, sonríe o se pone serio según su felicidad, duerme con sus «Z z z» y se ensucia visiblemente si no lo bañas.
- **Nombre editable**: ponle el nombre que quieras y hazlo tuyo.
- Carcasa lila y pantalla LCD verde, en homenaje a las portátiles clásicas.

### ⏰ El Tiempo Pasa de Verdad
- Las necesidades evolucionan mientras juegas **y también mientras el juego está cerrado**: al reabrirlo, tu mascota habrá crecido y tendrá más hambre o sueño según las horas transcurridas.
- Progreso offline con tope de una semana, para que volver de vacaciones no sea un drama.
- **Nunca muere**: MuseTama es un compañero, no una responsabilidad.
- **Guardado automático** cada pocos segundos y al cerrar.

### 🔒 100% Local y Sin Dependencias
- Sin cuentas, sin anuncios, sin conexión a internet y sin telemetría.
- Ejecutable único para Windows: descargas, doble clic y a cuidarlo.
- Desde el código solo necesitas Python 3.10+ con Tkinter (incluido en la instalación estándar).

---

## 💻 Descarga y ejecución

1. Ve a la sección [**Releases**](https://github.com/laretrocueva/MuseTama/releases/latest) y descarga **`MuseTama.exe`**.
2. Ejecútalo directamente en Windows (no requiere instalación).
3. Tu progreso se guarda localmente en `%APPDATA%\MuseTama\save.json`.

> *Nota sobre SmartScreen:* al ser un proyecto homebrew sin firma digital, Windows puede mostrar un aviso la primera vez. Pulsa **Más información → Ejecutar de todas formas**.

---

## 🕹️ Controles

| Acción | Qué hace |
| :--- | :--- |
| 🍎 **Alimentar** | Sube el hambre (y un poco la felicidad) |
| 🎮 **Jugar** | Sube la felicidad, gasta energía |
| 🌙 **Dormir / ☀️ Despertar** | Recupera energía mientras duerme |
| 🫧 **Limpiar** | Sube la higiene |
| ✏️ **Nombre + Enter** | Cambia el nombre de tu mascota |

---

## 📂 Archivos del proyecto

```text
MuseTama/
├── main.py                  # Punto de entrada
├── musetama/
│   ├── game.py              # Lógica: necesidades, evolución, tiempo y guardado
│   └── app.py               # Interfaz Tkinter y dibujo pixel-art
├── tests/
│   └── test_game.py         # Tests de la lógica con unittest
└── .github/workflows/
    └── build-windows.yml    # Compilación automática del .exe en Windows
```

La lógica del juego está separada de la interfaz para poder probarla sin pantalla.

---

## 🛠️ Ejecutar y compilar desde código

### Ejecutar (Windows)

```powershell
git clone https://github.com/laretrocueva/MuseTama.git
cd MuseTama
python main.py
```

### Compilar el .exe

```powershell
pip install pyinstaller
pyinstaller --onefile --windowed --name MuseTama main.py
```

El ejecutable queda en `dist\MuseTama.exe`. Es exactamente lo mismo que hace el workflow de GitHub Actions en cada push a `main`; al publicar una etiqueta `v*`, el `.exe` se adjunta automáticamente a la release.

### Tests

```powershell
python -m unittest discover -s tests -v
```

---

## 💾 Dónde guarda los datos

En Windows: `%APPDATA%\MuseTama\save.json`
(por ejemplo, `C:\Users\TuUsuario\AppData\Roaming\MuseTama\save.json`).

Borra ese archivo si quieres empezar de cero con un huevo nuevo.
En Linux/macOS (para pruebas) usa `~/.local/share/MuseTama/save.json`.

---

## 🤖 Creado con Muse

**MuseTama** es un juego homebrew creado con **Muse**, el agente personal de Meta AI, junto a **Plodi — La Retro Cueva**.

La idea, la dirección y la publicación son de Plodi; el diseño de la mascota, la programación, los tests y este README nacieron de una conversación con Muse. Una pequeña prueba de hasta dónde puede llegar crear software retro charlando con tu agente personal.

---

## 📄 Licencia

Distribuido bajo licencia [MIT](LICENSE) © 2026 Plodi.

---

<div align="center">

**🕹️ La Retro Cueva · Design by Plodi ✨**

*Apps y juegos retro gratuitos, sin anuncios y pensados para funcionar en local respetando tu privacidad.*

</div>
