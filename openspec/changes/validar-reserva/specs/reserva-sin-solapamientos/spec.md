## ADDED Requirements

### Requirement: Datos de la reserva derivados de los servicios

El sistema MUST exigir un cliente activo, un peluquero activo y al menos un servicio activo. El peluquero MUST ofrecer cada servicio seleccionado. La duración y el precio MUST ser las sumas de los valores de los servicios elegidos, y el fin MUST calcularse desde el inicio añadiendo la duración total.

#### Scenario: Calcular una cita con dos servicios
- **GIVEN** un cliente activo y un peluquero disponible que ofrece dos servicios activos de 30 y 15 minutos, de 20 y 10 euros
- **WHEN** se valida una cita futura que comienza a las 10:00
- **THEN** la duración es de 45 minutos, el precio es de 30 euros y la cita termina a las 10:45

#### Scenario: Rechazar una reserva con datos no válidos
- **GIVEN** un cliente o peluquero inactivo, o una selección sin servicios, con un servicio inactivo o que el peluquero no ofrece
- **WHEN** se intenta crear o actualizar la reserva
- **THEN** la validación la rechaza y el intento no se guarda

### Requirement: La cita completa debe caber en el horario aplicable

El sistema MUST exigir un inicio futuro y un fin posterior, en el mismo día de la zona horaria del proyecto. La cita completa MUST quedar dentro de un bloque semanal activo, salvo que haya una excepción para esa fecha. Si hay excepción, el sistema MUST usar solo ese horario especial o rechazar toda la fecha si está cerrada.

#### Scenario: La cita termina justo al cerrar
- **GIVEN** un bloque aplicable de 09:00 a 13:00, sin reservas que ocupen ese tramo
- **WHEN** se solicita una cita futura de 12:30 a 13:00
- **THEN** la regla de horario permite la cita

#### Scenario: La cita cruza un hueco entre bloques
- **GIVEN** dos bloques activos, de 09:00 a 13:00 y de 16:00 a 20:00
- **WHEN** se solicita una cita de 12:45 a 16:15
- **THEN** se rechaza porque ningún bloque contiene la cita completa

#### Scenario: Un cierre excepcional anula la apertura habitual
- **GIVEN** que el horario semanal abre a las 10:00 pero una excepción marca ese día como cerrado
- **WHEN** se intenta reservar a las 10:00
- **THEN** se rechaza aunque la hora aparezca en el horario semanal

#### Scenario: La apertura especial sustituye al horario semanal
- **GIVEN** un horario semanal de 09:00 a 13:00 y una excepción de apertura de 16:00 a 18:00
- **WHEN** se comparan dos solicitudes válidas en lo demás, de 10:00 a 10:30 y de 16:00 a 16:30
- **THEN** se rechaza la primera y se permite la segunda

#### Scenario: El intervalo no es futuro o cruza la medianoche
- **GIVEN** una cita que empieza en el pasado, termina a la misma hora o antes de empezar, o termina otro día local
- **WHEN** se comprueba su disponibilidad
- **THEN** la regla de horario la rechaza

### Requirement: El peluquero no puede tener dos reservas que se solapen

El sistema MUST rechazar cualquier intervalo que se cruce con otra cita no cancelada del mismo peluquero. Al editar, MUST excluir la propia cita de la comparación. Dos citas que solo comparten un extremo MUST poder aceptarse cuando se cumplan las demás reglas.

#### Scenario: Rechazar una cita que empieza antes de que termine otra
- **GIVEN** una cita no cancelada del mismo peluquero de 10:00 a 10:30
- **WHEN** se intenta guardar otra de 10:15 a 10:45
- **THEN** la segunda se rechaza y la primera permanece intacta

#### Scenario: Aceptar dos citas seguidas
- **GIVEN** una cita no cancelada del mismo peluquero de 10:00 a 10:30
- **WHEN** se solicita otra de 10:30 a 11:00 que cumple las demás reglas
- **THEN** la regla de solapamiento permite la segunda cita

#### Scenario: Ignorar una cancelación o una cita de otro peluquero
- **GIVEN** que solo coinciden una cita cancelada del mismo peluquero y otra no cancelada de un peluquero distinto
- **WHEN** se solicita una cita para el primer peluquero
- **THEN** esas dos citas no bloquean la solicitud

#### Scenario: Guardar una edición sin que la cita se bloquee a sí misma
- **GIVEN** una reserva futura válida y sin otras citas que se crucen con ella
- **WHEN** se edita sin modificar su intervalo y se mantienen las demás condiciones
- **THEN** la propia reserva no impide guardar la edición

#### Scenario: Mantener la cita original cuando una edición entra en conflicto
- **GIVEN** una reserva existente y otra cita no cancelada del mismo peluquero
- **WHEN** se intenta mover la primera a un intervalo que se cruza con la segunda
- **THEN** se rechaza la edición y la primera conserva su intervalo anterior
