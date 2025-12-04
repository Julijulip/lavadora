from lavadora_base import LavadoraBase

class LavadoraInteligente(LavadoraBase):
    def __init__(self, kilos, tipo_ropa, potencia_kw, estrato):
        super().__init__(kilos, tipo_ropa, potencia_kw, estrato)

        # Atributos adicionales
        self._wifi = True
        self._sensores = True

        # Sonido especial de encendido futurista
        self._reproducir_sonido("sonidos/encender-inteligente.wav")
        print("[Sistema] Lavadora inteligente iniciada.")


    #MÉTODO POLIMÓRFICO -> LAVAR
    def lavar(self):
        print("Lavado inteligente optimizado con sensores...")

        # Sonido futurista de inicio de lavado
        self._reproducir_sonido("sonidos/lavando.wav")

        # Detecta automáticamente el tipo de ropa
        self.detectar_tipo_ropa()


    #DETECCIÓN DE ROPA
  
    def detectar_tipo_ropa(self):
        if not self._sensores:
            print("Sensores desactivados.")
            return

        # Sonido de sensor
        self._reproducir_sonido("sonidos/beep.wav")

        # Lógica original tuya 
        if self._kilos < 5:
            self._tipo_ropa = "delicada"
        elif self._kilos <= 15:
            self._tipo_ropa = "normal"
        else:
            self._tipo_ropa = "pesada"

        print(f"[Sensor] Tipo de ropa detectado automáticamente: {self._tipo_ropa}")

    #CONEXIÓN A WIFI
    def conectar_wifi(self):
        if not self._wifi:
            print("Wi-Fi no disponible.")
            return
        
        # Sonido de conexión
        self._reproducir_sonido("sonidos/wifi.wav")

        print("[Wi-Fi] Enviando reporte del lavado al propietario...")
