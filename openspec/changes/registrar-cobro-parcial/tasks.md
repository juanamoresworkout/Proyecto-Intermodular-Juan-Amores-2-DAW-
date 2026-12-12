## 1. Revisar la regla

- [ ] 1.1 Revisar que los términos sin cobrar, parcial y completa se usan para describir el saldo y no como campos del modelo.
- [ ] 1.2 Confirmar qué formularios y vistas de Billing aplican las validaciones de importe y acumulado.

## 2. Verificar alta y edición

- [ ] 2.1 Preparar un usuario autorizado y facturas de prueba aisladas de 40,00 €.
- [ ] 2.2 Comprobar el primer cobro de 30,00 € y la liquidación exacta con otros 10,00 €.
- [ ] 2.3 Comprobar que se rechazan 0,00 €, los importes negativos, un cobro que sobrepasa el saldo y cualquier cobro positivo adicional si el saldo ya es cero.
- [ ] 2.4 Comprobar que editar un cobro no lo suma dos veces y que una edición rechazada conserva su importe anterior.
- [ ] 2.5 Comprobar que los cobros de otra factura no cuentan y registrar el comando y la salida real de las pruebas de Billing.

## 3. Revisar y cerrar

- [ ] 3.1 Contrastar el resultado real con los escenarios y acordar cualquier cambio necesario antes de tocar Django.
- [ ] 3.2 Marcar solo las comprobaciones realizadas; archivar cuando se cierre el cambio.
- [ ] 3.3 Preparar la copia de entrega en `specs/openspec/registrar-cobro-parcial/` y referenciarla en `specs/README.md`.
