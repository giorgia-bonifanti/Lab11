from dataclasses import dataclass
from datetime import timedelta

@dataclass
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    distanza: float
    tipo: str
    durata:timedelta
    anno: int

    def __str__(self):
        return f"Tratta {self.id}: {self.id_stazione1} <-> {self.id_stazione2} ({self.anno})"