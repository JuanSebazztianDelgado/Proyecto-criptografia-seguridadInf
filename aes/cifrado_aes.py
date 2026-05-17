
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import os

# ─── CONFIGURACIÓN ─────────────────────────────────────────
MODO = AES.MODE_CBC        # Modos: MODE_CBC, MODE_CTR, MODE_GCM
BITS_CLAVE = 256           # Opciones: 128, 192, 256
BYTES_CLAVE = BITS_CLAVE // 8

def generar_clave(ruta_clave):
    """Genera y guarda una clave secreta aleatoria."""
    clave = get_random_bytes(BYTES_CLAVE)
    with open(ruta_clave, 'wb') as f:
        f.write(clave)
    print(f"[+] Clave de {BITS_CLAVE} bits generada y guardada en: {ruta_clave}")
    return clave

def cargar_clave(ruta_clave):
    """Carga la clave desde archivo."""
    with open(ruta_clave, 'rb') as f:
        return f.read()

def cifrar_archivo(ruta_entrada, ruta_salida, ruta_clave):
    """Cifra un archivo usando AES-CBC."""
    clave = cargar_clave(ruta_clave)
    iv = get_random_bytes(16)   # Vector de inicialización (IV) aleatorio

    cipher = AES.new(clave, MODO, iv)

    with open(ruta_entrada, 'rb') as f:
        datos = f.read()

    datos_cifrados = cipher.encrypt(pad(datos, AES.block_size))

    # Guardamos IV + datos cifrados juntos
    with open(ruta_salida, 'wb') as f:
        f.write(iv + datos_cifrados)

    print(f"[+] Archivo cifrado guardado en: {ruta_salida}")
    print(f"[i] IV usado (hex): {iv.hex()}")

def descifrar_archivo(ruta_entrada, ruta_salida, ruta_clave):
    """Descifra un archivo AES-CBC."""
    clave = cargar_clave(ruta_clave)

    with open(ruta_entrada, 'rb') as f:
        contenido = f.read()

    # Extraemos IV (primeros 16 bytes) y datos cifrados
    iv = contenido[:16]
    datos_cifrados = contenido[16:]

    cipher = AES.new(clave, MODO, iv)
    datos = unpad(cipher.decrypt(datos_cifrados), AES.block_size)

    with open(ruta_salida, 'wb') as f:
        f.write(datos)

    print(f"[+] Archivo descifrado guardado en: {ruta_salida}")

# ─── EJECUCIÓN ──────────────────────────────────────────────
if __name__ == "__main__":
    base        = os.path.expanduser("~/proyecto_cripto")
    ruta_clave  = f"{base}/aes/clave_secreta.key"
    original    = f"{base}/archivos_prueba/credenciales.txt"
    cifrado     = f"{base}/aes/credenciales.enc"
    descifrado  = f"{base}/aes/credenciales_recuperadas.txt"

    print("=" * 50)
    print("   CIFRADO SIMÉTRICO AES - Modo CBC")
    print("=" * 50)

    # 1. Generar clave
    generar_clave(ruta_clave)

    # 2. Cifrar
    print("\n[CIFRADO]")
    cifrar_archivo(original, cifrado, ruta_clave)

    # 3. Descifrar
    print("\n[DESCIFRADO]")
    descifrar_archivo(cifrado, descifrado, ruta_clave)

    # 4. Comparar resultados
    print("\n[VERIFICACIÓN]")
    with open(original, 'r') as f: contenido_original = f.read()
    with open(descifrado, 'r') as f: contenido_recuperado = f.read()

    if contenido_original == contenido_recuperado:
        print("[✓] El archivo recuperado es IDÉNTICO al original.")
    else:
        print("[✗] ERROR: Los archivos no coinciden.")

    print("\n[CONTENIDO RECUPERADO]")
    print(contenido_recuperado)
