# main.py
# Sistema integral de gestión de clientes, servicios y reservas
# Punto de entrada con menú interactivo

import sys
import os
from datetime import datetime

# Agregar el directorio actual al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from clases.cliente import Cliente
from clases.servicios_concretos import ReservaSalas, AlquilerEquipos, AsesoriaEspecializada
from clases.reserva import Reserva
from clases.excepciones import ClienteError, ServicioError, ReservaError
from utils.logger import log_evento

# Listas globales para almacenar objetos
clientes = []
servicios = []
reservas = []

def inicializar_servicios():
    """Crea servicios de ejemplo."""
    global servicios
    try:
        sala = ReservaSalas("Sala Ejecutiva", 25000, 20)
        equipo = AlquilerEquipos("Laptop Gamer", 15000, "Computación")
        asesoria = AsesoriaEspecializada("Python Avanzado", 30000, "senior")
        servicios.extend([sala, equipo, asesoria])
        log_evento("Servicios de ejemplo inicializados")
    except Exception as e:
        log_evento(f"Error inicializando servicios: {e}", "critical")

def registrar_cliente():
    """Solicita datos al usuario y crea un cliente."""
    print("\n=== REGISTRAR NUEVO CLIENTE ===")
    try:
        nombre = input("Nombre completo: ").strip()
        email = input("Email: ").strip()
        telefono = input("Teléfono (solo dígitos): ").strip()
        
        cliente = Cliente(nombre, email, telefono)
        clientes.append(cliente)
        print(f"✅ Cliente registrado exitosamente:\n{cliente}")
        return cliente
    except ClienteError as e:
        print(f"❌ Error: {e}")
        log_evento(f"Error registrando cliente: {e}", "warning")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        log_evento(f"Error inesperado en registro cliente: {e}", "error")
        return None

def listar_clientes():
    """Muestra todos los clientes registrados."""
    if not clientes:
        print("⚠️ No hay clientes registrados.")
        return
    print("\n=== LISTA DE CLIENTES ===")
    for i, c in enumerate(clientes, 1):
        print(f"{i}. {c}")

def listar_servicios():
    """Muestra los servicios disponibles."""
    print("\n=== SERVICIOS DISPONIBLES ===")
    for i, s in enumerate(servicios, 1):
        print(f"{i}. {s.describir()}")

def crear_reserva():
    """Solicita datos para crear una reserva."""
    print("\n=== CREAR NUEVA RESERVA ===")
    
    if not clientes:
        print("⚠️ Primero debe registrar al menos un cliente.")
        return None
    
    if not servicios:
        print("⚠️ No hay servicios disponibles.")
        return None
    
    # Seleccionar cliente
    listar_clientes()
    try:
        idx_cliente = int(input("Seleccione número de cliente: ")) - 1
        if idx_cliente < 0 or idx_cliente >= len(clientes):
            raise ValueError("Cliente no válido")
        cliente = clientes[idx_cliente]
    except (ValueError, IndexError) as e:
        print(f"❌ Error: {e}")
        return None
    
    # Seleccionar servicio
    listar_servicios()
    try:
        idx_servicio = int(input("Seleccione número de servicio: ")) - 1
        if idx_servicio < 0 or idx_servicio >= len(servicios):
            raise ValueError("Servicio no válido")
        servicio = servicios[idx_servicio]
    except (ValueError, IndexError) as e:
        print(f"❌ Error: {e}")
        return None
    
    # Duración
    try:
        duracion = float(input("Duración (horas o días según servicio): "))
        if duracion <= 0:
            raise ValueError("La duración debe ser positiva")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return None
    
    # Parámetros adicionales según tipo de servicio
    params = {}
    if isinstance(servicio, ReservaSalas):
        try:
            params['personas'] = int(input("Número de personas: "))
        except ValueError:
            print("❌ Número inválido, se usará 1 por defecto")
            params['personas'] = 1
    elif isinstance(servicio, AlquilerEquipos):
        params['equipo'] = input("Nombre del equipo a alquilar: ").strip()
        seguro = input("¿Desea seguro extra? (s/n): ").strip().lower()
        params['seguro'] = seguro == 's'
    elif isinstance(servicio, AsesoriaEspecializada):
        params['tema'] = input("Tema de la asesoría: ").strip()
    
    # Crear reserva con manejo de excepciones
    try:
        reserva = Reserva(cliente, servicio, duracion, datetime.now(), **params)
        reservas.append(reserva)
        print(f"✅ Reserva creada exitosamente en estado '{reserva.estado}'")
        
        # Preguntar si desea confirmar ahora
        confirmar = input("¿Desea confirmar la reserva ahora? (s/n): ").strip().lower()
        if confirmar == 's':
            reserva.confirmar()
            print(f"✅ Reserva confirmada. Costo total: ${reserva.calcular_costo_total():,.0f}")
        else:
            print(f"💰 Costo estimado: ${reserva.calcular_costo_total():,.0f}")
        
        return reserva
    except (ReservaError, ServicioError) as e:
        print(f"❌ Error al crear reserva: {e}")
        log_evento(f"Error creando reserva: {e}", "warning")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        log_evento(f"Error inesperado creando reserva: {e}", "error")
        return None

def gestionar_reservas():
    """Menú para gestionar reservas existentes."""
    if not reservas:
        print("⚠️ No hay reservas registradas.")
        return
    
    print("\n=== GESTIÓN DE RESERVAS ===")
    for i, r in enumerate(reservas, 1):
        print(f"{i}. {r}")
    
    try:
        idx = int(input("Seleccione número de reserva a gestionar: ")) - 1
        if idx < 0 or idx >= len(reservas):
            raise ValueError("Reserva no válida")
        reserva = reservas[idx]
        
        print(f"\nEstado actual: {reserva.estado}")
        print("Opciones:")
        print("1. Confirmar reserva")
        print("2. Cancelar reserva")
        print("3. Completar reserva")
        print("4. Calcular costo con impuesto")
        print("5. Calcular costo con descuento")
        op = input("Seleccione opción: ").strip()
        
        if op == "1":
            reserva.confirmar()
            print("✅ Reserva confirmada")
        elif op == "2":
            reserva.cancelar()
            print("✅ Reserva cancelada")
        elif op == "3":
            reserva.completar()
            print("✅ Reserva completada")
        elif op == "4":
            costo = reserva.calcular_costo_total(incluir_impuesto=True)
            print(f"💰 Costo total con impuesto (19%): ${costo:,.0f}")
        elif op == "5":
            try:
                desc = float(input("Descuento (0-50%): ")) / 100
                costo = reserva.calcular_costo_total(descuento=desc)
                print(f"💰 Costo total con descuento: ${costo:,.0f}")
            except ValueError:
                print("❌ Descuento inválido")
        else:
            print("❌ Opción no válida")
    except (ValueError, ReservaError) as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        log_evento(f"Error gestionando reserva: {e}", "error")

def demo_operaciones():
    """Ejecuta 10 operaciones completas (válidas e inválidas) para demostración."""
    print("\n=== DEMOSTRACIÓN DE 10 OPERACIONES (con errores controlados) ===")
    
    # Operación 1: Cliente válido
    try:
        c1 = Cliente("Juan Perez", "juan@mail.com", "12345678")
        clientes.append(c1)
        print("✅ 1. Cliente válido creado")
    except Exception as e:
        print(f"❌ 1. {e}")
    
    # Operación 2: Cliente inválido (email malo)
    try:
        c2 = Cliente("Ana", "correo malo", "12345")
        clientes.append(c2)
    except Exception as e:
        print(f"❌ 2. Cliente inválido (email): {e}")
    
    # Operación 3: Servicio sala
    try:
        sala = ReservaSalas("Sala pequeña", 10000, 5)
        servicios.append(sala)
        print("✅ 3. Servicio sala creado")
    except Exception as e:
        print(f"❌ 3. {e}")
    
    # Operación 4: Servicio con precio negativo (inválido)
    try:
        malo = ReservaSalas("Sala mala", -5000, 10)
    except Exception as e:
        print(f"❌ 4. Servicio inválido: {e}")
    
    # Operación 5: Reserva válida
    try:
        reserva1 = Reserva(c1, sala, 2, datetime.now(), personas=3)
        reservas.append(reserva1)
        reserva1.confirmar()
        print("✅ 5. Reserva válida creada y confirmada")
    except Exception as e:
        print(f"❌ 5. {e}")
    
    # Operación 6: Reserva con capacidad excedida (inválida)
    try:
        reserva2 = Reserva(c1, sala, 1, datetime.now(), personas=10)
    except Exception as e:
        print(f"❌ 6. Reserva con capacidad excedida: {e}")
    
    # Operación 7: Alquiler equipo válido
    try:
        equipo = AlquilerEquipos("Tablet", 8000, "Tablet")
        servicios.append(equipo)
        reserva3 = Reserva(c1, equipo, 3, datetime.now(), equipo="Tablet", seguro=True)
        reservas.append(reserva3)
        print("✅ 7. Alquiler de equipo válido")
    except Exception as e:
        print(f"❌ 7. {e}")
    
    # Operación 8: Alquiler equipo no disponible
    try:
        proyector = AlquilerEquipos("Proyector", 12000, "Proyector")
        servicios.append(proyector)
        reserva4 = Reserva(c1, proyector, 1, datetime.now(), equipo="Proyector")
    except Exception as e:
        print(f"❌ 8. Equipo no disponible: {e}")
    
    # Operación 9: Asesoría válida
    try:
        asesoria = AsesoriaEspecializada("Marketing Digital", 25000, "master")
        servicios.append(asesoria)
        reserva5 = Reserva(c1, asesoria, 4, datetime.now(), tema="Estrategias SEO")
        reservas.append(reserva5)
        print("✅ 9. Asesoría válida creada")
    except Exception as e:
        print(f"❌ 9. {e}")
    
    # Operación 10: Asesoría con tema corto (inválida)
    try:
        reserva6 = Reserva(c1, asesoria, 1, datetime.now(), tema="IA")
    except Exception as e:
        print(f"❌ 10. Asesoría tema inválido: {e}")
    
    print("\n✅ Demostración completada. Revise el archivo de logs para más detalles.\n")

def main():
    """Función principal con menú interactivo."""
    inicializar_servicios()
    
    while True:
        print("\n" + "="*50)
        print("   SISTEMA DE GESTIÓN - SOFTWARE FJ")
        print("="*50)
        print("1. Registrar cliente")
        print("2. Listar clientes")
        print("3. Listar servicios disponibles")
        print("4. Crear reserva")
        print("5. Gestionar reservas")
        print("6. Ver todas las reservas")
        print("7. Ejecutar demostración (10 operaciones)")
        print("8. Salir")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            listar_clientes()
        elif opcion == "3":
            listar_servicios()
        elif opcion == "4":
            crear_reserva()
        elif opcion == "5":
            gestionar_reservas()
        elif opcion == "6":
            if reservas:
                for r in reservas:
                    print(r)
            else:
                print("⚠️ No hay reservas registradas.")
        elif opcion == "7":
            demo_operaciones()
        elif opcion == "8":
            print("👋 Saliendo del sistema. ¡Hasta luego!")
            log_evento("Sistema finalizado por el usuario")
            break
        else:
            print("❌ Opción no válida. Intente nuevamente.")
        
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    log_evento("=== INICIO DEL SISTEMA ===")
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrumpido por el usuario.")
        log_evento("Sistema interrumpido por usuario", "warning")
    except Exception as e:
        print(f"\n❌ Error crítico: {e}")
        log_evento(f"Error crítico no manejado: {e}", "critical")
    finally:
        log_evento("=== FIN DEL SISTEMA ===\n")