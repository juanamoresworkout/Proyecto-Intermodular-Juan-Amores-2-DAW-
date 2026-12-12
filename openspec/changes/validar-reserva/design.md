## Context

El Proyecto Intermodular usa Django para gestionar las reservas. En `core/services.py` ya existen funciones que calculan los datos de la cita y comprueban la disponibilidad; la tarea es formalizar el comportamiento y contrastarlo con pruebas antes de cambiarlo.

## Goals / Non-Goals

**Objetivos:** cubrir alta y edición, uso de la zona horaria del proyecto, excepciones de horario y límites exactos entre citas. Corroborar el resultado con pruebas reproducibles.

**Fuera de alcance:** cambiar la interfaz, el modelo de horarios o los pagos. No se garantiza aquí la exclusión de dos escrituras concurrentes; una consulta de disponibilidad por sí sola no la garantiza.

## Decisions

1. **Calcular antes de validar el horario.** `validar_reserva` comprueba el cliente, el profesional y los servicios. `calcular_datos_reserva` suma las duraciones y los importes con `Decimal`, y obtiene el final a partir del inicio. Así se comprueba la cita completa, no solo su primera hora.
2. **Aplicar un único horario para la fecha.** `cabe_en_horario` interpreta las horas en la zona del proyecto. Si hay una excepción para esa fecha, esta sustituye al horario semanal: cierre implica rechazo; apertura especial limita las horas a ese bloque. Sin excepción, un solo bloque semanal activo debe contener el intervalo completo.
3. **Comparar intervalos con límites estrictos.** Hay cruce si el inicio propuesto es anterior al fin existente y el fin propuesto es posterior al inicio existente. Se comprueba solo el mismo peluquero, se excluyen las canceladas y, al editar, la propia reserva. Así 10:00–10:30 y 10:30–11:00 no se cruzan.
4. **Verificar sin reescribir lo que funciona.** Probar las reglas con datos aislados y fechas futuras controladas. Si un escenario falla, registrar la diferencia antes de decidir si se debe ajustar el código o la especificación.

## Risks / Trade-offs

- [Las pruebas dependen del día y la hora] → Controlar el reloj y configurar explícitamente el horario, la fecha y la zona en las pruebas.
- [Una prueba de servicio no prueba el alta o edición de extremo a extremo] → Comprobar también que un intento rechazado no cree una fila ni sobrescriba una reserva existente.
