# Cálculo de horas semanales por recurso

## Información académica

- **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
- **Curso:** Fundamentos de Programación (213022)
- **Grupo:** 213022_622
- **Actividad:** Fase 5 - Evaluación Final POA
- **Problema:** 5
- **Estudiante:** John Mario Restrepo Restrepo

## Descripción

Este proyecto implementa un programa en Python para calcular el total de horas
trabajadas de cada recurso de un equipo durante una semana laboral, de lunes a
viernes. Después de realizar el cálculo, el programa clasifica la jornada de
cada recurso según el siguiente criterio:

- **Sobretiempo:** cuando el total de horas es superior a 40 horas semanales.
- **Horario estándar:** cuando el total es menor o igual a 40 horas semanales.

El ejercicio aplica conceptos básicos de programación como matrices, ciclos
`for`, funciones, constantes, condicionales y salida de información en consola.

## Objetivo

Desarrollar una solución que permita procesar una matriz de datos con las horas
trabajadas por cada integrante de un equipo, calcular el total semanal y
mostrar un informe con la clasificación correspondiente.

## Estructura del proyecto

```text
Codigo Python/
├── total_horas_semanales.py
└── README.md
```

### Archivo principal

`total_horas_semanales.py` contiene:

- La matriz `horas_equipo`, con los nombres y las horas trabajadas de lunes a
  viernes.
- La función `calcular_jornada(fila)`, que suma las horas y determina la
  clasificación de la jornada.
- La función `mostrar_informe(matriz)`, que presenta los resultados en forma de
  tabla.
- La función `main()`, que inicia la ejecución del programa.

## Requisitos

- Python 3.8 o una versión posterior.
- No se requieren librerías externas.

## Ejecución

Desde la carpeta del proyecto, ejecutar:

```bash
python total_horas_semanales.py
```

En algunos sistemas puede ser necesario utilizar:

```bash
python3 total_horas_semanales.py
```

## Ejemplo de salida

```text
==============================================================
      INFORME DE HORAS SEMANALES POR RECURSO
==============================================================
Recurso              Total horas   Clasificacion
--------------------------------------------------------------
Carlos Gomez                42.0   Sobretiempo
Laura Perez                 40.0   Horario estandar
Andres Rojas                45.0   Sobretiempo
Marta Diaz                  36.5   Horario estandar
==============================================================
```

## Lógica de solución

1. Se define una matriz con la información de cada recurso.
2. El programa recorre cada fila de la matriz.
3. Se suman las horas de lunes a viernes, omitiendo la posición donde está el
   nombre del recurso.
4. El total se compara con el umbral de 40 horas.
5. Se muestra el nombre, el total calculado y la clasificación de la jornada.

## Observaciones

Los datos de entrada se encuentran directamente en la variable `horas_equipo`.
Para probar otros casos, se pueden modificar los nombres y las horas de la
matriz conservando el formato:

```python
["Nombre del recurso", lunes, martes, miercoles, jueves, viernes]
```

## Autor

**John Mario Restrepo Restrepo**  
Universidad Nacional Abierta y a Distancia (UNAD)
