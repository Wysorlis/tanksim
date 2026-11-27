# coding: utf-8
from abc import ABC, abstractmethod


class Device(ABC):
    @abstractmethod
    def update(self, dt: float):
        pass