import pygame

class LavadoraBase:
    def __init__(self, kilos, tipo_ropa, potencia_kw, estrato):
        self._kilos = kilos
        self._tipo_ropa = tipo_ropa
        self.__estado = "apagada"
        self._tiempo_lavado = 0
        
        # Datos económicos
        self._precio_kilo = 1000
        self._aumento_especial = 0.05
        self._iva = 0.19
        
        # Energía
        self._potencia_kw = potencia_kw
        self._estrato = estrato

        # Inicialización del sistema de sonido
        pygame.mixer.init()

   
    # Método General para Reproducir Sonido
    def _reproducir_sonido(self, archivo):
        try:
            sonido = pygame.mixer.Sound(archivo)
            sonido.play()
        except Exception as e:
            print(f"[ERROR DE SONIDO] {e}")

  
    # Método de validacion de encendido
    def _revisar_encendida(self):
        if self.__estado != "encendida":
            print(" ERROR: La lavadora está apagada. Enciéndela primero.")
            return False
        return True

    
    # Métodos públicos
    def encender(self):
        self.__estado = "encendida"
        print("*Sonido:* Lavadora encendida")
        self._reproducir_sonido("sonidos/inicio.wav")
    
    def apagar(self):
        self.__estado = "apagada"
        print("*Sonido:* Lavadora apagada")
        self._reproducir_sonido("sonidos/final-ciclo.wav")
    
    def iniciar_lavado(self):
        if not self._revisar_encendida():
            return
        
        try:
            self._validar_kilos()
        except ValueError as e:
            print("Error", e)
            return
        
        self._llenar()
        self._agregar_jabon()
        self.lavar()
        self._enjuagar()
        self.secar()
        
        # Reporte automático
        self._generar_reporte()

        print("Proceso de lavado completado.")

   
    # Métodos protegidos
    def _validar_kilos(self):
        if 5 <= self._kilos <= 40:
            return True
        else:
            raise ValueError("Los kilos deben de estar entre 5 y 40 kg.")
    
    def _llenar(self):
        if not self._revisar_encendida():
            return
        print("LLenando agua (7 segundos)...")
        self._reproducir_sonido("sonidos/llenando-agua.wav")
        
    def _agregar_jabon(self):
        if not self._revisar_encendida():
            return
        print("Agregando jabón y detergente...")
        self._reproducir_sonido("sonidos/llenando-jabon.wav")
    
    def _enjuagar(self):
        if not self._revisar_encendida():
            return
        print("Enjuagando...")
        self._reproducir_sonido("sonidos/enjuagar.wav")
        
    def secar(self):
        if not self._revisar_encendida():
            return
        print("Secando...")
        self._reproducir_sonido("sonidos/secando.wav")
        
        
    # Método polimorfico (Para Sobrescribir en las Clases hijas)
    def lavar(self):
        if not self._revisar_encendida():
            return
        print("Lavando (método genérico de la clase base)")
        self._reproducir_sonido("sonidos/lavando.wav")
        
   
    # Método principal del ciclo
    def ciclo_terminado(self):
        print("Ciclo finalizado")     
        self._reproducir_sonido("sonidos/apagado.wav")


    # Cáculo de Consumo y Costos
    def _calcular_consumo_kw(self):
        """
        Calcula el consumo de energía en kW/h basado en el tiempo estimado de lavado.
        1 ciclo completo = 0.5 horas por defecto.
        """
        horas = 0.5
        return self._potencia_kw * horas

    def _calcular_costo_lavado(self):
        """
        Aplica costo base + IVA + estrato.
        """
        consumo = self._calcular_consumo_kw()
        costo_base = (self._kilos * self._precio_kilo) + (consumo * 600)

        if self._tipo_ropa.lower() in ["delicada", "lana", "seda"]:
            costo_base += costo_base * self._aumento_especial

        if self._estrato == 1:
            costo_base *= 0.80
        elif self._estrato == 2:
            costo_base *= 0.90
        elif self._estrato == 3:
            costo_base *= 1.00
        else:
            costo_base *= 1.10

        costo_total = costo_base + (costo_base * self._iva)
        return round(costo_total, 2)

    # Generar Reporte Automático
    def _generar_reporte(self):
        costo_total = self._calcular_costo_lavado()
        costo_base = self._kilos * self._precio_kilo
        iva = costo_total - costo_base
        utilidad = costo_base * 0.30
        
        print("\n===== REPORTE DEL LAVADO =====")
        print(f"Kilos de ropa: {self._kilos} kg")
        print(f"Tipo de ropa: {self._tipo_ropa}")
        print(f"Estrato: {self._estrato}")
        print(f"Potencia: {self._potencia_kw} kW")
        print(f"Costo total del lavado: ${costo_total}")
        print("================================\n")
        
        return costo_total, iva, utilidad
