# coding: utf-8
from dataclasses import dataclass
from math import isfinite

from tanksim.tank import Tank
from tanksim.devices.device import Device


@dataclass
class SourceState:
    liquid_massflow: float = 0.0  # kg/s


class Source(Device):
    def __init__(self, name: str, tank: Tank, massflow: float):
        self._name = name
        self.tank = tank

        self.state = SourceState()
        
        self.is_enabled = False
        self.massflow = massflow

    def update(self, dt: float):
        pass
    
    def enable(self):
        self.is_enabled = True
        self.state.liquid_massflow = self._massflow
    
    def disable(self):
        self.is_enabled = False
        self.state.liquid_massflow = 0.0

    @property
    def name(self) -> str:
        return self._name

    @property
    def massflow(self) -> float:
        return self.state.liquid_massflow

    @massflow.setter
    def massflow(self, value: float):
        if not isfinite(value):
            raise ValueError("Source mass flow must be finite.")

        self._massflow = value
        self.state.liquid_massflow = value if self.is_enabled else 0.0

