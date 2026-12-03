# Ficha del problema · Unidad 4

Almendra Olivares · Diciembre de 2026

## Pregunta y alcance

¿Cuánto se desplaza el extremo libre de una viga nueva al aplicarle una carga puntual? Se estima la magnitud de la flecha en milímetros para comparar respuestas dentro del dominio del CSV docente. Se supone un voladizo rectangular, material lineal elástico, pequeñas deformaciones y carga estática transversal en la punta.

## Datos y referencia física

El archivo datos_vigas_test08.csv reúne 12 vigas con cinco cargas por viga. Las entradas son longitud, ancho, altura, módulo de elasticidad y carga. El coeficiente de Poisson es constante (0,2). La etiqueta delta_mm es sintética y el archivo declara un origen analítico con cortante.

La referencia independiente es la flecha de Euler–Bernoulli: I = b h³/12 y δ = PL³/(3EI). Con P en N, E en Pa y las dimensiones en m, la flecha queda en m. Se multiplica por 1000 para compararla con la etiqueta. La hipótesis es que, para una misma viga, la flecha aumenta proporcionalmente con la carga. El modelo de referencia omite el aporte de cortante.

## Partición y evaluación

Se reserva cada viga completa mediante beam_id. Dividir por filas puede subestimar el error en vigas nuevas porque el entrenamiento ya contiene otras cargas de la misma geometría. Con semilla 7 se obtienen nueve vigas de entrenamiento y tres de prueba. El escalador se ajusta únicamente con entrenamiento. Si se ajustaran hiperparámetros, se reservarían grupos de validación dentro de entrenamiento.

El MAE y el RMSE se expresan en mm. Para comparar un modelo aprendido con la referencia, se propone como criterio del ejercicio que reduzca el MAE global respecto de Euler–Bernoulli en las mismas vigas de prueba. Se revisará también el MAE por viga. Una decisión de diseño requeriría tolerancias del proyecto y datos independientes de validación física.

## Comprobaciones

- Las unidades de PL³/(EI) se reducen a metros.
- En V000/C01, la fórmula entrega 0,456969 mm y el CSV registra 0,463849 mm. La diferencia absoluta es 0,006880 mm.
- La intersección entre las vigas de entrenamiento y prueba debe estar vacía. El archivo auditoria.py del test ejecuta este control.
