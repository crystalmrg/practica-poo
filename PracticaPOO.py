# Crystal Rodriguez 24-1206
# Práctica de POO - Prof. Willis Polanco
# Clases: Motor, Coche, Garaje, PracticaPOO

import random


# CLASE MOTOR
# ============================================================

class Motor:
    def __init__(self, potencia: int):
        self.__litros_de_aceite: int = 0      # Privado, por defecto 0
        self.__potencia: int = potencia        # Privado, recibe parámetro

    # --- Getters ---
    def get_litros_de_aceite(self) -> int:
        return self.__litros_de_aceite

    def get_potencia(self) -> int:
        return self.__potencia

    # --- Setters ---
    def set_litros_de_aceite(self, litros: int):
        self.__litros_de_aceite = litros

    def set_potencia(self, potencia: int):
        self.__potencia = potencia

    def __str__(self):
        return f"Motor(potencia={self.__potencia} CV, aceite={self.__litros_de_aceite}L)"


# CLASE COCHE
# ============================================================

class Coche:
    def __init__(self, marca: str, modelo: str):
        self.__motor: Motor = Motor(100)       # Motor por defecto 100 CV
        self.__marca: str = marca
        self.__modelo: str = modelo
        self.__precio_averias: float = 0.0     # Precio acumulado de averías

    # --- Getters ---
    def get_motor(self) -> Motor:
        return self.__motor

    def get_marca(self) -> str:
        return self.__marca

    def get_modelo(self) -> str:
        return self.__modelo

    def get_precio_averias(self) -> float:
        return self.__precio_averias

    # --- Método acumularAvería ---
    def acumular_averia(self, importe: float):
        self.__precio_averias += importe

    def __str__(self):
        return (f"Coche: {self.__marca} {self.__modelo} | "
                f"Averías acumuladas: RD${self.__precio_averias:.2f} | "
                f"{self.__motor}")


# CLASE GARAJE
# ============================================================

class Garaje:
    def __init__(self):
        self.__coche: Coche = None             # Solo un coche a la vez
        self.__nombre_averia: str = ""
        self.__num_coches_atendidos: int = 0   # Contador total

    # --- Aceptar coche ---
    def aceptar_coche(self, coche: Coche, averia: str) -> bool:
        if self.__coche is not None:
            print(f"  ❌ Garaje ocupado. No puede aceptar a {coche.get_marca()} {coche.get_modelo()}.")
            return False

        self.__coche = coche
        self.__nombre_averia = averia
        self.__num_coches_atendidos += 1
        print(f"  ✅ Garaje acepta: {coche.get_marca()} {coche.get_modelo()} | Avería: '{averia}'")
        return True

    # --- Devolver coche ---
    def devolver_coche(self):
        if self.__coche is None:
            print("  ⚠️  El garaje ya está vacío.")
            return

        # Importe aleatorio de la avería (entre 50 y 500)
        importe = round(random.uniform(50, 500), 2)
        self.__coche.acumular_averia(importe)
        print(f"  🔧 Avería '{self.__nombre_averia}' reparada. Costo: RD${importe:.2f}")

        # Si la avería es "aceite", incrementar 10 litros
        if self.__nombre_averia.lower() == "aceite":
            litros_actuales = self.__coche.get_motor().get_litros_de_aceite()
            self.__coche.get_motor().set_litros_de_aceite(litros_actuales + 10)
            print(f"  🛢️  Aceite incrementado. Total: {self.__coche.get_motor().get_litros_de_aceite()}L")

        print(f"  🚗 {self.__coche.get_marca()} {self.__coche.get_modelo()} ha salido del garaje.")
        self.__coche = None
        self.__nombre_averia = ""

    def get_num_coches_atendidos(self) -> int:
        return self.__num_coches_atendidos


# CLASE PRINCIPAL - PracticaPOO
# ============================================================

def main():
    print("=" * 55)
    print("       PRÁCTICA POO - Prof. Willis Polanco")
    print("=" * 55)

    # Crear el garaje
    garaje = Garaje()

    # Crear 2 coches
    coche1 = Coche("Toyota", "Corolla")
    coche2 = Coche("Honda", "Civic")

    # ---- RONDA 1 ----
    print("\n📍 RONDA 1")
    garaje.aceptar_coche(coche1, "aceite")
    garaje.devolver_coche()

    garaje.aceptar_coche(coche2, "frenos")
    garaje.devolver_coche()

    # ---- RONDA 2 ----
    print("\n📍 RONDA 2")
    garaje.aceptar_coche(coche1, "batería")

    # Intentar meter coche2 mientras garaje está ocupado
    garaje.aceptar_coche(coche2, "aceite")

    garaje.devolver_coche()

    garaje.aceptar_coche(coche2, "aceite")
    garaje.devolver_coche()

    # ---- INFORMACIÓN FINAL ----
    print("\n" + "=" * 55)
    print("         INFORMACIÓN FINAL DE LOS COCHES")
    print("=" * 55)
    print(coche1)
    print(coche2)
    print(f"\nTotal de coches atendidos por el garaje: {garaje.get_num_coches_atendidos()}")
    print("=" * 55)


if __name__ == "__main__":
    main()
