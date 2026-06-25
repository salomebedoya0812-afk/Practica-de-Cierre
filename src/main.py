from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent.parent 

DATA_FILE = BASE_DIR / 'data' / 'produccion_final.csv'
REPORTS_DIR = BASE_DIR / 'reportes'
REPORT_FILE = REPORTS_DIR / 'reporte_final.txt'


def cargar_datos(ruta):
    registros = []
    with open(ruta, encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            fila['cantidad'] = int(fila['cantidad']) 
            registros.append(fila)
    return registros


def filtrar_registros_validos(registros):
    return [r for r in registros if r['cantidad'] > 0] 


def calcular_totales_por_finca(registros):
    totales = {}
    for r in registros:
        finca = r['finca']
        totales[finca] = totales.get(finca, 0) + r['cantidad']
    return totales


def construir_reporte(registros, totales):
    total_general = sum(r['cantidad'] for r in registros)
    finca_destacada = max(totales, key=totales.get)

    lineas = []
    lineas.append('ENTREGA FINAL - REPORTE DE PRODUCCION RURAL')
    lineas.append('=' * 55)
    lineas.append(f'Total de registros analizados: {len(registros)}')
    lineas.append(f'Total general de produccion: {total_general}')
    lineas.append(f'Finca destacada: {finca_destacada} ({totales[finca_destacada]})')
    lineas.append('')
    lineas.append('Totales por finca:')
    for finca, total in sorted(totales.items()):
        lineas.append(f'- {finca}: {total}')
    lineas.append('')
    lineas.append('Mejoras aplicadas:')
    lineas.append('- Escribe aqui las mejoras que aplicaste despues de la retroalimentacion.')
    lineas.append('')
    lineas.append('Transferencia:')
    lineas.append('- Explica en que otro contexto podrias aplicar este aprendizaje.')
    return '\n'.join(lineas)


def guardar_reporte(texto):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, 'w', encoding='utf-8') as archivo:
        archivo.write(texto) 


def main():
    registros = cargar_datos(DATA_FILE)
    registros_validos = filtrar_registros_validos(registros)
    totales = calcular_totales_por_finca(registros_validos)
    reporte = construir_reporte(registros_validos, totales)
    guardar_reporte(reporte)
    print(reporte)
    print('\nReporte generado en:', REPORT_FILE)


if __name__ == '__main__':
    main()
