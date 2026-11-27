# coding: utf-8
from typing import override
from dataclasses import dataclass
from math import isfinite

from tanksim.tank import Tank
from tanksim.devices import Source


@dataclass
class SourceState:
    liquid_massflow: float = 0.0  # kg/s


class Trap(Source):
    def __init__(self, name: str, tank: Tank, drainage_time: float, drainage_heigth: float, trigger_heigth: float):
        if not isfinite(drainage_time) or drainage_time <= 0.0:
            raise ValueError("Drainage time must be finite and positive.")

        if not isfinite(drainage_heigth) or drainage_heigth < 0.0:
            raise ValueError("Drainage heigth must be finite and positive.")
        
        self.drainage_time = drainage_time
        self.drainage_heigth = drainage_heigth
        self.trigger_heigth = trigger_heigth
        self.opening_timer = 0.0

        self.is_open = False

        massflow = 0.0
        super().__init__(name=name, tank=tank, massflow=massflow)

    @override
    def update(self, dt: float):
        if not self.is_enabled:
            return
        
        if not self.is_open and self.tank.level >= self.trigger_heigth:
            mass_above_trap = self.tank.liquid_density * (self.tank.level - self.drainage_heigth) * self.tank.geometry.surface
            self.massflow = - mass_above_trap / self.drainage_time
            self.opening_timer = 0.0
            self.is_open = True

        if self.opening_timer >= self.drainage_time:
            self.is_open = False
            self.massflow = 0.0

        if self.is_open:
            self.opening_timer += dt



        
        



