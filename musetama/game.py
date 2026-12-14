"""Lógica de MuseTama, separada de la interfaz para poder probarla."""

from __future__ import annotations

import json
import os
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path


def _clamp(value: float) -> float:
    return max(0.0, min(100.0, float(value)))


def default_save_path() -> Path:
    """Carpeta de datos del usuario: %APPDATA%\\MuseTama en Windows."""
    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / "MuseTama" / "save.json"
    xdg = os.environ.get("XDG_DATA_HOME")
    base = Path(xdg) if xdg else Path.home() / ".local" / "share"
    return base / "MuseTama" / "save.json"


@dataclass
class MuseTamaGame:
    name: str = "MuseTama"
    hunger: float = 80.0      # 100 = saciado
    happiness: float = 80.0
    energy: float = 85.0
    hygiene: float = 90.0
    age_seconds: float = 0.0
    sleeping: bool = False
    last_saved_at: float = field(default_factory=time.time)

    # --- estado derivado -------------------------------------------------
    @property
    def stage(self) -> str:
        minutes = self.age_seconds / 60
        if minutes < 2:
            return "huevo"
        if minutes < 60:
            return "bebé"
        if minutes < 24 * 60:
            return "niño"
        return "adulto"

    @property
    def mood(self) -> str:
        if self.sleeping:
            return "durmiendo"
        lowest = min(self.hunger, self.happiness, self.energy, self.hygiene)
        if lowest < 20:
            return "necesita cuidados"
        if lowest < 45:
            return "un poco decaído"
        if self.happiness >= 80:
            return "feliz"
        return "tranquilo"

    def status_message(self) -> str:
        if self.stage == "huevo":
            return "El huevo se mueve… ¡está a punto de eclosionar!"
        if self.sleeping:
            return f"{self.name} está durmiendo. Zzz…"
        if self.hunger < 25:
            return f"{self.name} tiene mucha hambre."
        if self.energy < 25:
            return f"{self.name} está agotado, necesita dormir."
        if self.hygiene < 30:
            return f"{self.name} necesita un buen baño."
        if self.happiness < 30:
            return f"{self.name} está aburrido. ¿Jugamos?"
        return f"{self.name} está {self.mood}."

    # --- paso del tiempo ---------------------------------------------------
    def tick(self, elapsed_seconds: float) -> None:
        """Avanza el reloj del juego (también sirve para el tiempo offline)."""
        if elapsed_seconds <= 0:
            return
        # Tope de una semana: volver tras mucho tiempo no debe ser un castigo.
        elapsed_seconds = min(elapsed_seconds, 7 * 24 * 3600)
        hours = elapsed_seconds / 3600
        self.age_seconds += elapsed_seconds
        if self.stage == "huevo":
            return
        if self.sleeping:
            self.energy = _clamp(self.energy + 30 * hours)
            self.hunger = _clamp(self.hunger - 2 * hours)
            self.happiness = _clamp(self.happiness - 1 * hours)
            self.hygiene = _clamp(self.hygiene - 1 * hours)
            if self.energy >= 100:
                self.sleeping = False
        else:
            self.hunger = _clamp(self.hunger - 6 * hours)
            self.happiness = _clamp(self.happiness - 4 * hours)
            self.energy = _clamp(self.energy - 5 * hours)
            self.hygiene = _clamp(self.hygiene - 3 * hours)

    # --- acciones ------------------------------------------------------------
    def _awake_guard(self) -> str | None:
        if self.stage == "huevo":
            return "Todavía es un huevo. Dale un momentito…"
        if self.sleeping:
            return f"{self.name} está durmiendo. Despiértalo primero."
        return None

    def feed(self) -> str:
        if msg := self._awake_guard():
            return msg
        if self.hunger >= 98:
            return f"{self.name} ya está llenísimo."
        self.hunger = _clamp(self.hunger + 28)
        self.happiness = _clamp(self.happiness + 5)
        self.hygiene = _clamp(self.hygiene - 4)
        return f"¡Ñam! A {self.name} le ha encantado."

    def play(self) -> str:
        if msg := self._awake_guard():
            return msg
        if self.energy < 12:
            return f"{self.name} está demasiado cansado para jugar."
        self.happiness = _clamp(self.happiness + 22)
        self.energy = _clamp(self.energy - 10)
        self.hunger = _clamp(self.hunger - 5)
        self.hygiene = _clamp(self.hygiene - 3)
        return f"¡{self.name} se lo ha pasado pipa jugando!"

    def toggle_sleep(self) -> str:
        if self.stage == "huevo":
            return "El huevo ya está descansando a su manera."
        self.sleeping = not self.sleeping
        if self.sleeping:
            return f"{self.name} se ha acurrucado. Buenas noches."
        return f"¡{self.name} se ha despertado!"

    def clean(self) -> str:
        if msg := self._awake_guard():
            return msg
        if self.hygiene >= 98:
            return f"{self.name} ya está reluciente."
        self.hygiene = _clamp(self.hygiene + 45)
        self.happiness = _clamp(self.happiness + 4)
        return f"{self.name} está limpio y contento."

    # --- guardado --------------------------------------------------------------
    def to_dict(self) -> dict:
        data = asdict(self)
        data["last_saved_at"] = time.time()
        return data

    @classmethod
    def from_dict(cls, data: dict, now: float | None = None) -> "MuseTamaGame":
        game = cls(
            name=str(data.get("name") or "MuseTama")[:24],
            hunger=_clamp(data.get("hunger", 80)),
            happiness=_clamp(data.get("happiness", 80)),
            energy=_clamp(data.get("energy", 85)),
            hygiene=_clamp(data.get("hygiene", 90)),
            age_seconds=max(0.0, float(data.get("age_seconds", 0))),
            sleeping=bool(data.get("sleeping", False)),
            last_saved_at=float(data.get("last_saved_at", time.time())),
        )
        now = time.time() if now is None else now
        game.tick(now - game.last_saved_at)  # progreso mientras estaba cerrado
        game.last_saved_at = now
        return game

    def save(self, path: Path | None = None) -> Path:
        path = path or default_save_path()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.to_dict(), ensure_ascii=False, indent=2),
                        encoding="utf-8")
        return path

    @classmethod
    def load(cls, path: Path | None = None) -> "MuseTamaGame":
        path = path or default_save_path()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return cls()
        return cls.from_dict(data)
