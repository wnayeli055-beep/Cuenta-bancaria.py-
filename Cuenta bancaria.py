# Definición de la clase CuentaBancaria
class CuentaBancaria:
    # Método constructor con atributos
    def __init__(self, numero_cuenta, titular, tipo_cuenta, saldo=0.0):
        self.numero_cuenta = numero_cuenta
        self.titular = titular
        self.tipo_cuenta = tipo_cuenta
        self.saldo = saldo

    # Método 1: Mostrar información de la cuenta
    def mostrar_informacion(self):
        print("Información de la cuenta:")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Titular: {self.titular}")
        print(f"Tipo de cuenta: {self.tipo_cuenta}")
        print(f"Saldo actual: ${self.saldo:.2f}")
        print("-" * 40)

    # Método 2: Depositar dinero
    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f" Depósito exitoso. Se agregó ${monto:.2f} a la cuenta de {self.titular}.")
            print(f" Nuevo saldo: ${self.saldo:.2f}")
        else:
            print(" El monto a depositar debe ser mayor a 0.")
        print("-" * 40)

    # Método 3: Retirar dinero
    def retirar(self, monto):
        if monto <= 0:
            print(" El monto a retirar debe ser mayor a 0.")
        elif monto > self.saldo:
            print(f" Fondos insuficientes. Saldo disponible: ${self.saldo:.2f}")
        else:
            self.saldo -= monto
            print(f" Retiro exitoso. Se retiró ${monto:.2f} de la cuenta de {self.titular}.")
            print(f" Nuevo saldo: ${self.saldo:.2f}")
        print("-" * 40)

# === Creación de al menos 3 objetos diferentes ===
cuenta1 = CuentaBancaria("10012345", "Wendy Brito", "Ahorros", 600.00)
cuenta2 = CuentaBancaria("20054321", "Catalina Guarnizo", "Corriente", 2100.00)
cuenta3 = CuentaBancaria("30098765", "Alba Brito", "Ahorros", 456.00)

# === Ejecución del programa ===
print("=" * 50)
print("        SISTEMA DE CUENTAS BANCARIAS")
print("=" * 50)

# Mostrar información inicial de cada cuenta
cuenta1.mostrar_informacion()
cuenta2.mostrar_informacion()
cuenta3.mostrar_informacion()

# Realizar operaciones
cuenta1.depositar(250.50)
cuenta2.retirar(400.00)
cuenta3.depositar(150.75)
cuenta1.retirar(1000.00)  # Prueba de fondos insuficientes

# Mostrar estado final
print("\n Estado final de las cuentas:")
cuenta1.mostrar_informacion()
cuenta2.mostrar_informacion()
cuenta3.mostrar_informacion() 
