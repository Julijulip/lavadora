from lavadora_base import LavadoraBase
from lavadora_estandar import LavadoraEstandar
from lavadora_inteligente import LavadoraInteligente
import time


class SistemaLavaSmart:
    def __init__(self):
        self.lavadora = None
        self.clientes_atendidos = 0
        self.total_facturado = 0
        self.total_iva = 0
        self.total_ganancia = 0
        
    def seleccionar_tipo_lavado(self):
        print("\nSeleccione el tipo de lavado:")
        print("1. Lavadora Estándar")
        print("2. Lavadora Inteligente")
        
        opcion = input("opción: ")
        
        if opcion == "1":
            return "estandar"
        elif opcion == "2":
            return "inteligente"  
        else:
            print("Opción inválida, intente de nuevo.")
            return self.seleccionar_tipo_lavado()
        
    def crear_lavadora(self):

        kilos = int(input("Ingrese kilos de ropa: "))

        # Validación: NO permitir kilos fuera del rango
        if kilos < 5 or kilos > 40:
            print("❌ ERROR: Los kilos deben estar entre 5 y 40. Cerrando creación...")
            time.sleep(5)
            return

        tipo_ropa = input("Tipo de ropa: ")
        potencia = float(input("Potencia kW: "))
        estrato = int(input("Estrato: "))

        tipo = self.seleccionar_tipo_lavado()

        if tipo == "estandar":
            self.lavadora = LavadoraEstandar(kilos, tipo_ropa, potencia, estrato)
        else:
            self.lavadora = LavadoraInteligente(kilos, tipo_ropa, potencia, estrato)

        print("\nLavadora creada con éxito.\n")
        time.sleep(5)

        
    def menu(self):
        while True:
            print("\n--- MENU LAVA SMART ---")

            # Solo mostrar opción 1 si NO existe lavadora
            if self.lavadora is None:
                print("1. Crear lavadora")

            print("2. Encender")
            print("3. Validar kilos")
            print("4. Llenar agua")
            print("5. Agregar jabón")
            print("6. Lavar")
            print("7. Enjuagar")
            print("8. Secar")
            print("9. Apagar")
            print("10. Salir")
            print("11. Resumen del dueño")

            op = input("Opción: ")

            # Si no hay lavadora, permitir opción 1
            if op == "1" and self.lavadora is None:
                self.crear_lavadora()
                continue

            # Si ya existe lavadora, bloquear opción 1
            if op == "1" and self.lavadora is not None:
                print("❌ Ya existe una lavadora creada. No puede crear otra.")
                time.sleep(5)
                continue

            # ------------------ RESTO DEL MENÚ ------------------ #

            if op == "2":
                if self.lavadora:
                    self.lavadora.encender()
                else:
                    print("Primero cree una lavadora.")
                time.sleep(5)
            
            elif op == "3":
                if self.lavadora:
                    try:
                        self.lavadora._validar_kilos()
                        print("Kilos validados correctamente.")
                    except Exception as e:
                        print("Error:", e)
                else:
                    print("No hay lavadora creada.")
                time.sleep(5)

            elif op == "4":
                if self.lavadora:
                    self.lavadora._llenar()
                else:
                    print("No hay lavadora creada.")
                time.sleep(5)

            elif op == "5":
                if self.lavadora:
                    self.lavadora._agregar_jabon()
                else:
                    print("No hay lavadora creada.")
                time.sleep(5)

            elif op == "6":
                if self.lavadora:
                    self.lavadora.lavar()
                    
                    # Generar reporte
                    costo_total, iva, utilidad = self.lavadora._generar_reporte()
                    self.clientes_atendidos += 1
                    self.total_facturado += costo_total
                    self.total_iva += iva
                    self.total_ganancia += utilidad

                    # Conectar WiFi si es inteligente
                    if isinstance(self.lavadora, LavadoraInteligente):
                        self.lavadora.conectar_wifi()

                else:
                    print("No hay lavadora creada.")
                time.sleep(5)

            elif op == "7":
                if self.lavadora:
                    self.lavadora._enjuagar()
                else:
                    print("No hay lavadora creada.")
                time.sleep(5)

            elif op == "8":
                if self.lavadora:
                    self.lavadora.secar()
                else:
                    print("No hay lavadora creada.")
                time.sleep(5)

            elif op == "9":
                if self.lavadora:
                    self.lavadora.apagar()
                else:
                    print("No hay lavadora creada.")
                time.sleep(5)

            elif op == "10":
                print("Saliendo del sistema...")
                time.sleep(2)
                break
            
            elif op == "11":
                print("\n===== RESUMEN DEL DUEÑO =====")
                print(f"Clientes atendidos: {self.clientes_atendidos}")
                print(f"Total facturado: ${self.total_facturado}")
                print(f"IVA total cobrado: ${self.total_iva}")
                print(f"Ganancia neta: ${self.total_ganancia}")
                print("================================\n")
                time.sleep(5)

            else:
                print("Opción inválida.")
                time.sleep(3)
