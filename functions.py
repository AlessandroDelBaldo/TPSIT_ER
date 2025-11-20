import re

class EspressioneRegolare:
    def __init__(self, espressione):
        self.espressione = espressione
    
    def crea(self):
        return re.compile(self.espressione)