
import hashlib
import os
import json
from datetime import datetime

base = os.path.expanduser("~/proyecto_cripto")

def calcular_hash(ruta_archivo, algoritmo='sha256'):
    """Calcula el hash de un archivo."""
    h = hashlib.new(algoritmo)
    with open(ruta_archivo, 'rb') as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

def guardar_hashes(directorio, ruta_bd):
    """Guarda los hashes de todos los archivos en un directorio."""
    bd = {}
    for archivo in os.listdir(directorio):
        ruta = os.path.join(directorio, archivo)
        if os.path.isfile(ruta):
            bd[archivo] = {
                'sha256': calcular_hash(ruta, 'sha256'),
                'md5':    calcular_hash(ruta, 'md5'),
                'fecha':  datetime.now().isoformat()
            }
            print(f"  [+] {archivo}: {bd[archivo]['sha256'][:32]}...")

    with open(ruta_bd, 'w') as f:
        json.dump(bd, f, indent=4)
    print(f"\n[+] Base de datos de hashes guardada en: {ruta_bd}")

def verificar_integridad(directorio, ruta_bd):
    """Compara los hashes actuales contra los registrados."""
    with open(ruta_bd, 'r') as f:
        bd = json.load(f)

    print("\n[VERIFICACIÓN DE INTEGRIDAD]")
    archivos_ok       = 0
    archivos_alterados = 0

    for archivo, info in bd.items():
        ruta = os.path.join(directorio, archivo)
        if not os.path.exists(ruta):
            print(f"  [!] AUSENTE:   {archivo} — Archivo eliminado o movido")
            archivos_alterados += 1
            continue

        hash_actual = calcular_hash(ruta, 'sha256')
        if hash_actual == info['sha256']:
            print(f"  [✓] ÍNTEGRO:   {archivo}")
            archivos_ok += 1
        else:
            print(f"  [✗] ALTERADO:  {archivo}")
            print(f"      Hash original: {info['sha256']}")
            print(f"      Hash actual:   {hash_actual}")
            archivos_alterados += 1

    print(f"\nResumen: {archivos_ok} íntegros, {archivos_alterados} alterados/ausentes")

# ─── EJECUCIÓN ──────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("   FUNCIONES HASH Y VERIFICACIÓN DE INTEGRIDAD")
    print("=" * 55)

    dir_prueba = f"{base}/archivos_prueba"
    bd_hashes  = f"{base}/hash/hashes_registrados.json"

    # Crear archivos de prueba adicionales
    with open(f"{dir_prueba}/informe.txt", 'w') as f:
        f.write("Informe confidencial — Versión 1.0\nFecha: 2025-01-01")
    with open(f"{dir_prueba}/config.cfg", 'w') as f:
        f.write("[servidor]\nhost=192.168.1.1\npuerto=8080")

    # 1. Calcular y guardar hashes originales
    print("\n[1] CALCULAR HASHES ORIGINALES")
    guardar_hashes(dir_prueba, bd_hashes)

    # 2. Verificar integridad (sin cambios)
    print("\n[2] PRIMERA VERIFICACIÓN — Sin cambios")
    verificar_integridad(dir_prueba, bd_hashes)

    # 3. Modificar un archivo
    print("\n[3] MODIFICAR UN ARCHIVO (simular alteración)")
    with open(f"{dir_prueba}/informe.txt", 'a') as f:
        f.write("\n[MODIFICADO POR ATACANTE]")
    print("[!] informe.txt fue modificado.")

    # 4. Verificar integridad (con cambios)
    print("\n[4] SEGUNDA VERIFICACIÓN — Después de modificación")
    verificar_integridad(dir_prueba, bd_hashes)
