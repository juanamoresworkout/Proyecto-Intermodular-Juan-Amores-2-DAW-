## ADDED Requirements

### Requirement: Registrar cobros parciales y determinar el saldo

En el formulario de cobros, el sistema MUST exigir un importe mayor que cero. MUST permitir un cobro positivo inferior al saldo pendiente o igual a este. Para una factura de importe positivo, la suma guardada MUST servir como criterio para distinguir si está sin cobrar, parcialmente cobrada o completamente cobrada. No se exige mostrar ni persistir esas etiquetas.

#### Scenario: Factura todavía sin cobrar
- **GIVEN** una factura de 40,00 € sin cobros guardados
- **WHEN** se calcula el saldo a partir de sus cobros
- **THEN** quedan 40,00 € pendientes y la factura está sin cobrar

#### Scenario: Primer cobro parcial
- **GIVEN** una factura de 40,00 € sin cobros guardados
- **WHEN** se registra un cobro de 30,00 €
- **THEN** el cobro se guarda y la factura queda parcialmente cobrada con 10,00 € pendientes

#### Scenario: Liquidar el saldo exacto
- **GIVEN** una factura de 40,00 € con 30,00 € cobrados
- **WHEN** se registra otro cobro de 10,00 €
- **THEN** el cobro se guarda y la factura queda completamente cobrada con saldo cero

#### Scenario: Rechazar cero e importes negativos
- **GIVEN** una factura con saldo pendiente
- **WHEN** se intenta crear o editar un cobro con importe de 0,00 € o negativo
- **THEN** el formulario informa del error y no guarda el intento

### Requirement: Evitar el sobrecobro al crear o editar

El sistema MUST rechazar el alta o la edición si la suma de los otros cobros de la factura más el importe propuesto supera el total facturado. Al editar, MUST excluir el propio cobro del cálculo previo. Un rechazo MUST conservar los datos guardados.

#### Scenario: Rechazar un importe superior al saldo
- **GIVEN** una factura de 40,00 € con 30,00 € cobrados
- **WHEN** se intenta registrar un cobro adicional de 10,01 €
- **THEN** se informa del sobrecobro, no se crea un cobro y siguen pendientes 10,00 €

#### Scenario: Rechazar un cobro adicional cuando el saldo es cero
- **GIVEN** una factura de 40,00 € con 40,00 € cobrados
- **WHEN** se intenta registrar otro cobro de 0,01 €
- **THEN** se rechaza el nuevo cobro y el acumulado sigue en 40,00 €

#### Scenario: Editar un cobro sin sumarlo dos veces
- **GIVEN** una factura de 40,00 € con dos cobros de 20,00 € y 10,00 €
- **WHEN** se modifica el segundo cobro de 10,00 € a 20,00 €
- **THEN** se guarda la edición y el acumulado queda exactamente en 40,00 €

#### Scenario: Conservar el importe anterior tras una edición rechazada
- **GIVEN** una factura de 40,00 € con dos cobros de 20,00 € y 10,00 €
- **WHEN** se intenta subir el segundo a 20,01 €
- **THEN** se rechaza el intento y el segundo cobro conserva sus 10,00 €

#### Scenario: No sumar los cobros de otra factura
- **GIVEN** una factura A de 40,00 € sin cobros y otra factura B con 40,00 € cobrados
- **WHEN** se registra un cobro de 30,00 € en la factura A
- **THEN** se guarda en A, que queda con 10,00 € pendientes, sin modificar B
