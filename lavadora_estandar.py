from lavadora_base import LavadoraBase

class LavadoraEstandar(LavadoraBase):
    # Nuevo __init__ para agregar sonido al encendido
    def __init__(self, kilos, tipo_ropa, potencia_kw, estrato):
        super().__init__(kilos, tipo_ropa, potencia_kw, estrato)  # hereda la inicialización de la base
        self._reproducir_sonido("sonidos/inicio.wav")  # sonido característico de encendido

    # Polimorfismo → sobreescribe lavar()
    def lavar(self):
        print("Lavando en modo estándar")
        self._reproducir_sonido("sonidos/lavando.wav")
