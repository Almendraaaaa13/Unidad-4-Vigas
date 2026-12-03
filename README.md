# Test 1 Unidad 4

**Herramientas Computacionales para Ingeniería II · Universidad de Santiago de Chile**  
Almendra Olivares Bravo

El objetivo es evaluar cómo estimar la flecha en el extremo libre de una viga en voladizo que queda fuera del entrenamiento. Se trabaja con datos sintéticos de 12 vigas rectangulares sometidas a cinco cargas puntuales cada una. La variable de interés es `delta_mm`, el desplazamiento de la punta en milímetros.

## Archivos del repositorio

| Archivo | Contenido |
|---|---|
| [Ficha del problema](ficha_problema.md) | Supuestos del análisis, referencia de Euler–Bernoulli y comprobación numérica de un caso. |
| [Esquema de datos](esquema_datos.md) | Significado, unidades y rangos de las variables del CSV. |
| [Datos de las vigas](datos_vigas_test08.csv) | Los 60 casos de carga, identificados por viga (`beam_id`) y por caso (`case_id`). |

## Separación de los datos

Las cinco cargas de una misma viga comparten geometría y material. Si se reparten sus filas al azar, una viga puede aparecer tanto en entrenamiento como en prueba. Para evaluar el desempeño en vigas nuevas, se mantienen juntos los cinco casos de cada `beam_id`. Así quedan nueve vigas para entrenamiento y tres para prueba. El escalamiento se ajusta únicamente con los datos de entrenamiento.
