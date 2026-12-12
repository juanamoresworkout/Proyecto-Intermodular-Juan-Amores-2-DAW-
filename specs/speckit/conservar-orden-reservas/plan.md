# Plan: comprobar el orden de Reservas

La regla ya está en la vista `ReservaListView` (`core/views.py`). El `OrderingMixin` de `common/mixins.py` acepta `asc` y `desc` por ID. El listado incluye `templates/common/pagination.html`, que añade ese parámetro a los enlaces cuando es válido.

Usaría un entorno local con una cuenta autorizada y entre 6 y 10 reservas de prueba ya disponibles. En la ruta del listado, probaría los dos órdenes y un valor no reconocido. Miraría la URL y los IDs de las filas; no hace falta guardar ni borrar reservas durante la comprobación.

No voy a cambiar Django ni añadir pruebas automáticas para verificar esta regla. Si algo falla, primero anotaré qué enlace o qué orden no coincide.
