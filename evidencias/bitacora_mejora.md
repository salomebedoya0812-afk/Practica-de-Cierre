# Bitacora de mejora continua

## Datos generales

Nombre del estudiante: Salomé Bedoya
Grupo: ____________
Fecha: ____________
Entorno utilizado: Visual Studio Code con Python

## Registro de acciones, errores y ajustes

| No. | Accion realizada            | Resultado obtenido                                             | Error o mejora detectada                                           | Ajuste aplicado                                                                | Evidencia                                                 |
| --: | --------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------ | --------------------------------------------------------- |
|   1 | Abri el proyecto en VS Code | El proyecto se cargó correctamente                             | Ninguno                                                            | No fue necesario realizar ajustes                                              | proyecto_abierto.png                                |
|   2 | Verifique Python            | Python respondió correctamente y mostró la versión instalada   | Ninguno                                                            | No fue necesario realizar ajustes                                              | verificacion_python.png |
|   3 | Explore el CSV              | Se identificaron las columnas y registros del archivo de datos | Se detectó que las columnas reales debían compararse con el código | Se revisó la estructura del CSV para validar nombres de columnas               | Explore_el_CSV.png           |
|   4 | Ejecute main.py             | El programa presentó un error de archivo no encontrado         | Ruta incorrecta hacia el archivo CSV                               | Se corrigió BASE_DIR y el nombre del archivo produccion_final.csv              | mainpy_error.png                              |
|   5 | Corregi un error            | Se identificaron columnas inexistentes en el código            | Uso de cantidad_producida y estado, que no existían en el CSV      | Se reemplazó por cantidad y se validaron registros con cantidad mayor que cero | mainpy_corregido.png                             |
|   6 | Genere el reporte final     | Se creó correctamente reporte_final.txt                        | La carpeta de reportes debía garantizarse antes de guardar         | Se agregó la creación automática de la carpeta reportes                        | reporte_generado.png                             |
|   7 | Valide la entrega           | Validación completada correctamente                            | Ninguno                                                            | No fue necesario realizar ajustes adicionales                                  | validacion_de_la_entrega.png                  |

## Mejoras aplicadas

1. Corrección de rutas de acceso a archivos y carpetas del proyecto.
2. Corrección de nombres de columnas para que coincidieran con el CSV real.
3. Implementación de validación de registros y creación automática de la carpeta de reportes.

## Aprendizaje principal

Aprendí que una entrega final requiere verificar cuidadosamente las rutas de archivos, los nombres de las columnas y la estructura de los datos antes de ejecutar un programa. También comprendí la importancia de leer los mensajes de error para identificar problemas específicos y corregirlos de manera ordenada. Finalmente, entendí que la validación y la documentación son fundamentales para garantizar que un proyecto funcione correctamente y pueda ser utilizado o mejorado por otras personas.
