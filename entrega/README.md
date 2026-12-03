# Test 8 · Almendra Olivares Bravo

Con Python 3.12, desde esta carpeta:

    python -m pip install -r requirements.txt
    python auditoria.py

El script regenera salidas/control.txt, la partición por caso, los parámetros del escalador, las predicciones de Euler–Bernoulli y el MAE por viga. pipeline_para_auditar.py es el original docente. El CSV corresponde a las 12 vigas del test.

Para compilar el informe, ejecutar pdflatex T08_OlivaresAlmendra.tex o abrir el archivo .tex en Overleaf.

Para compilar la bibliografía desde el ZIP, conservar referencias.bib y revision.tex junto al .tex. Ejecutar pdflatex, bibtex (con el nombre base del informe), pdflatex y pdflatex. En Overleaf, importar el proyecto completo.

El PDF entregado por separado es idéntico al incluido en este ZIP. El identificador de las fuentes aparece en el PDF y en revision.tex. Para verificar el historial, ejecutar git clone fuentes.bundle copia y luego git -C copia rev-parse HEAD. El bundle contiene el commit de las fuentes del test. revision.tex se genera con ese identificador después del commit.
