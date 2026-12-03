# Esquema de datos · Vigas del Test 8

Archivo de entrada: datos_vigas_test08.csv, facilitado para la actividad. Cada fila corresponde a una carga aplicada a una viga. El par (beam_id, case_id) identifica un registro. Hay 60 registros en total. Los rangos corresponden al archivo entregado.

| Columna | Significado | Unidad o valores observados | Función |
|---|---|---|---|
| beam_id | Identificador de la viga | V000 a V011 | Grupo de partición |
| case_id | Identificador del caso de carga dentro de la viga | C01 a C05 | Identificación |
| L_m | Longitud del voladizo | 2,38010–5,10377 m | Entrada |
| b_m | Ancho de la sección rectangular | 0,24010–0,45303 m | Entrada |
| h_m | Altura de la sección en el plano de flexión | 0,54493–0,80749 m | Entrada |
| E_Pa | Módulo de elasticidad | Aprox. 2,768 × 10¹⁰–3,513 × 10¹⁰ Pa | Entrada |
| P_N | Magnitud de la carga puntual en la punta | 3481,04–23746,30 N | Entrada |
| nu | Coeficiente de Poisson | 0,2 (adimensional) | Propiedad constante |
| delta_mm | Magnitud de la flecha de punta | 0,139147–1,960308 mm | Etiqueta |
| origen | Procedencia declarada del dato | sintetico_analitico_con_cortante | Trazabilidad |
