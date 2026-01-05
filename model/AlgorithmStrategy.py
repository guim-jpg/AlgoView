from abc import ABC, abstractmethod
from typing import Any

class AlgorithmStrategy(ABC):
    @abstractmethod
    def execute(self):
        pass