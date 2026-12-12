## 1. Revisar la especificación

- [ ] 1.1 Revisar que la propuesta, el diseño y los escenarios describen el mismo alcance.
- [ ] 1.2 Confirmar qué flujos de alta y edición llaman a la validación y cómo muestran los errores.

## 2. Comprobar los escenarios en Django

- [ ] 2.1 Preparar datos aislados con reloj controlado, clientes y profesionales, bloques semanales, una excepción y servicios con duración y precio conocidos.
- [ ] 2.2 Comprobar los cálculos con dos servicios y el rechazo cuando no hay servicios aptos o el cliente o profesional no es válido.
- [ ] 2.3 Comprobar horario completo, inicio pasado, cruce de medianoche, hueco entre bloques y excepción que sustituye al horario semanal.
- [ ] 2.4 Comprobar cruce rechazado, cita contigua permitida, reserva cancelada y cita simultánea de otro peluquero.
- [ ] 2.5 Comprobar que editar sin cambiar la hora no provoca un conflicto consigo misma y que un rechazo deja la reserva anterior intacta.
- [ ] 2.6 Ejecutar las pruebas con el entorno de pruebas de Django. Registrar el comando y la salida real; no dar por aprobado ningún escenario por haber validado los Markdown.

## 3. Cerrar el cambio

- [ ] 3.1 Revisar las diferencias entre el comportamiento esperado y el observado. Si hace falta cambiar Django, acordar primero el ajuste.
- [ ] 3.2 Revisar el resultado con evidencias y marcar solo las tareas realmente terminadas.
- [ ] 3.3 Una vez cerrado el cambio, archivarlo y preparar su copia de entrega en `specs/openspec/validar-reserva/` con las pruebas que realmente se hayan hecho.
