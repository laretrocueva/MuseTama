"""Interfaz retro de MuseTama con Tkinter (sin dependencias externas)."""

from __future__ import annotations

import time
import tkinter as tk

from .game import MuseTamaGame

# Paleta de consola portátil noventera
SHELL = "#c8b8e8"      # carcasa lila
SHELL_DARK = "#8f7cc0"
SCREEN = "#cfe8b8"     # verde LCD
INK = "#24301c"
ACCENT = "#e85d75"
BUTTON = "#f4e9ff"

STATS = [
    ("hunger", "Hambre"),
    ("happiness", "Felicidad"),
    ("energy", "Energía"),
    ("hygiene", "Higiene"),
]


class MuseTamaApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.game = MuseTamaGame.load()
        self._last_tick = time.time()
        self._frame = 0
        self._save_counter = 0

        root.title("MuseTama")
        root.geometry("420x660")
        root.resizable(False, False)
        root.configure(bg=SHELL)
        root.protocol("WM_DELETE_WINDOW", self._on_close)

        tk.Label(root, text="M U S E T A M A", bg=SHELL, fg=INK,
                 font=("Courier New", 18, "bold")).pack(pady=(14, 2))
        tk.Label(root, text="La Retro Cueva · mascota virtual", bg=SHELL,
                 fg=SHELL_DARK, font=("Courier New", 10, "bold")).pack()

        # Nombre editable
        name_row = tk.Frame(root, bg=SHELL)
        name_row.pack(pady=(8, 4))
        tk.Label(name_row, text="Nombre:", bg=SHELL, fg=INK,
                 font=("Courier New", 11, "bold")).pack(side="left")
        self.name_var = tk.StringVar(value=self.game.name)
        entry = tk.Entry(name_row, textvariable=self.name_var, width=16,
                         font=("Courier New", 11), justify="center",
                         bg=BUTTON, fg=INK, relief="flat")
        entry.pack(side="left", padx=6)
        entry.bind("<Return>", lambda _e: self._rename())
        entry.bind("<FocusOut>", lambda _e: self._rename())

        # Pantalla LCD
        frame = tk.Frame(root, bg=INK, padx=6, pady=6)
        frame.pack(pady=6)
        self.canvas = tk.Canvas(frame, width=348, height=264, bg=SCREEN,
                                highlightthickness=0)
        self.canvas.pack()

        self.info_label = tk.Label(root, bg=SHELL, fg=INK,
                                   font=("Courier New", 11, "bold"))
        self.info_label.pack()
        self.message_label = tk.Label(root, bg=SHELL, fg=INK, wraplength=380,
                                      font=("Courier New", 11))
        self.message_label.pack(pady=(2, 6))

        # Barras de estado
        self.bars: dict[str, tk.Canvas] = {}
        for key, label in STATS:
            row = tk.Frame(root, bg=SHELL)
            row.pack(fill="x", padx=42, pady=2)
            tk.Label(row, text=label, width=10, anchor="w", bg=SHELL, fg=INK,
                     font=("Courier New", 11, "bold")).pack(side="left")
            bar = tk.Canvas(row, width=220, height=14, bg=BUTTON,
                            highlightthickness=1, highlightbackground=INK)
            bar.pack(side="left")
            self.bars[key] = bar

        # Botones de acción
        buttons = tk.Frame(root, bg=SHELL)
        buttons.pack(pady=14)
        actions = [
            ("🍎 Alimentar", self.game.feed),
            ("🎮 Jugar", self.game.play),
            ("🌙 Dormir", self.game.toggle_sleep),
            ("🫧 Limpiar", self.game.clean),
        ]
        self.sleep_button = None
        for i, (text, action) in enumerate(actions):
            btn = tk.Button(buttons, text=text, width=13, bg=BUTTON, fg=INK,
                            font=("Courier New", 11, "bold"), relief="raised",
                            activebackground=ACCENT,
                            command=lambda a=action: self._do(a))
            btn.grid(row=i // 2, column=i % 2, padx=6, pady=5)
            if "Dormir" in text:
                self.sleep_button = btn

        self._show(self.game.status_message())
        self._loop()

    # --- interacción -----------------------------------------------------
    def _rename(self) -> None:
        name = self.name_var.get().strip()[:24]
        if name and name != self.game.name:
            self.game.name = name
            self._show(f"Ahora se llama {name}.")
            self.game.save()
        self.name_var.set(self.game.name)

    def _do(self, action) -> None:
        self._show(action())
        self.game.save()
        self._refresh()

    def _show(self, message: str) -> None:
        self.message_label.configure(text=message)

    def _on_close(self) -> None:
        self.game.save()
        self.root.destroy()

    # --- bucle principal ---------------------------------------------------
    def _loop(self) -> None:
        now = time.time()
        self.game.tick(now - self._last_tick)
        self._last_tick = now
        self._frame += 1
        self._save_counter += 1
        if self._save_counter >= 20:  # guardado automático cada ~10 s
            self.game.save()
            self._save_counter = 0
        self._refresh()
        self.root.after(500, self._loop)

    def _refresh(self) -> None:
        g = self.game
        age_min = int(g.age_seconds // 60)
        age = f"{age_min // 60} h {age_min % 60} min" if age_min >= 60 else f"{age_min} min"
        self.info_label.configure(
            text=f"Etapa: {g.stage} · Edad: {age} · {g.mood}")
        if self.sleep_button is not None:
            self.sleep_button.configure(
                text="☀️ Despertar" if g.sleeping else "🌙 Dormir")
        for key, _label in STATS:
            value = getattr(g, key)
            bar = self.bars[key]
            bar.delete("all")
            color = ACCENT if value < 25 else "#5da85d" if value < 55 else "#3d7a3d"
            bar.create_rectangle(0, 0, 220 * value / 100, 14, fill=color, width=0)
        self._draw_pet()

    # --- dibujo pixel-art por código ---------------------------------------
    def _px(self, x: int, y: int, size: int, color: str) -> None:
        self.canvas.create_rectangle(x, y, x + size, y + size,
                                     fill=color, width=0)

    def _draw_pet(self) -> None:
        c = self.canvas
        c.delete("all")
        g = self.game
        # Fondo: suelo y estrellitas/píxeles decorativos
        c.create_rectangle(0, 214, 348, 264, fill="#a8cf8f", width=0)
        for x, y in [(30, 34), (300, 28), (62, 78), (286, 92), (160, 22)]:
            self._px(x, y, 6, "#8fbf72")
        bounce = 0 if g.sleeping else (6 if self._frame % 2 else 0)
        cx, ground = 174, 214 - bounce
        blink = (self._frame % 8 == 7) or g.sleeping

        if g.stage == "huevo":
            self._draw_egg(cx, ground)
        else:
            scale = {"bebé": 7, "niño": 9, "adulto": 11}[g.stage]
            self._draw_creature(cx, ground, scale, blink)

        if g.sleeping:
            c.create_text(cx + 78, ground - 118, text="Z z z", fill=INK,
                          font=("Courier New", 16, "bold"))
        if g.hygiene < 35 and g.stage != "huevo":
            for x, y in [(cx - 66, ground - 30), (cx + 54, ground - 58)]:
                self._px(x, y, 8, "#7a6a4f")

    def _draw_egg(self, cx: int, ground: int) -> None:
        wobble = 4 if self._frame % 2 else -4
        rows = [(3, "#fff6e8"), (5, "#fff6e8"), (6, "#ffd9e2"),
                (6, "#fff6e8"), (6, "#bfe3ff"), (5, "#fff6e8"), (3, "#fff6e8")]
        size = 13
        y = ground - len(rows) * size
        for count, color in rows:
            x = cx + wobble - count * size // 2
            for i in range(count):
                self._px(x + i * size, y, size - 1, color)
            y += size

    def _draw_creature(self, cx: int, ground: int, s: int, blink: bool) -> None:
        body, belly, cheek = "#7ec8e3", "#eaf7ff", "#f2a7bb"
        width, height = 9 * s, 8 * s
        x0, y0 = cx - width // 2, ground - height
        # Orejas/antenas
        for dx in (-3 * s, 2 * s):
            self._px(cx + dx, y0 - 2 * s, s, body)
            self._px(cx + dx, y0 - 3 * s, s, ACCENT)
        # Cuerpo redondeado por filas de píxeles
        for row in range(8):
            inset = s if row in (0, 7) else 0
            for col in range(inset // s, 9 - inset // s):
                color = belly if row >= 5 and 3 <= col <= 5 else body
                self._px(x0 + col * s, y0 + row * s, s - 1, color)
        # Pies
        self._px(x0 + s, ground, 2 * s, body)
        self._px(x0 + width - 3 * s, ground, 2 * s, body)
        # Ojos
        eye_y = y0 + 3 * s
        for dx in (-2 * s, s):
            if blink:
                self.canvas.create_rectangle(cx + dx, eye_y + s // 2,
                                             cx + dx + s, eye_y + s // 2 + 3,
                                             fill=INK, width=0)
            else:
                self._px(cx + dx, eye_y, s, INK)
                self._px(cx + dx + 2, eye_y + 2, max(3, s // 3), "white")
        # Mejillas y boca según felicidad
        self._px(x0 + s, y0 + 4 * s, s, cheek)
        self._px(x0 + width - 2 * s, y0 + 4 * s, s, cheek)
        mouth_y = y0 + 5 * s
        if self.game.happiness >= 50:
            self.canvas.create_arc(cx - s, mouth_y - s, cx + s, mouth_y + s,
                                   start=200, extent=140, style="arc",
                                   outline=INK, width=3)
        else:
            self.canvas.create_line(cx - s // 2, mouth_y, cx + s // 2, mouth_y,
                                    fill=INK, width=3)


def main() -> None:
    root = tk.Tk()
    MuseTamaApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
