## 🎯 Objetivo General

Desarrollar un sistema integral orientado a objetos en Python, sin uso de bases de datos, para gestionar clientes, servicios y reservas de la empresa Software FJ, aplicando rigurosamente los principios de abstracción, herencia, polimorfismo y encapsulación. El sistema debe incorporar manejo avanzado de excepciones con excepciones personalizadas, registro de eventos en archivos de logs, y ser capaz de ejecutarse de manera continua e ininterrumpida ante cualquier error, demostrando su estabilidad mediante al menos 10 operaciones completas que incluyan tanto registros válidos como inválidos.

---

## 📋 Objetivos Específicos

1. Implementar una clase abstracta `Servicio` con métodos abstractos para garantizar la extensibilidad del sistema.

2. Diseñar la clase `Cliente` con encapsulación y validaciones robustas de datos personales.

3. Crear tres servicios especializados que hereden de `Servicio` con cálculos de costo polimórficos.

4. Desarrollar la clase `Reserva` que integre cliente, servicio y estado con confirmación y cancelación.

5. Implementar métodos sobrecargados para calcular costos con impuestos o descuentos opcionales.

6. Construir excepciones personalizadas para clasificar errores de clientes, servicios y reservas.

7. Registrar todos los eventos y errores en un archivo de logs usando bloques try/except/finally.

8. Simular 10 operaciones completas (válidas e inválidas) demostrando estabilidad ante fallos.

9. Proveer una interfaz por consola que permita al usuario ingresar datos manualmente.

10. Garantizar que el sistema continúe ejecutándose sin interrupciones ante cualquier excepción.
