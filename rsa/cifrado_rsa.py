
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Random import get_random_bytes
import os

base = os.path.expanduser("~/proyecto_cripto/rsa")

def generar_par_claves(nombre, bits=2048):
    """Genera par de claves RSA y las guarda en archivos."""
    print(f"[+] Generando par de claves RSA de {bits} bits para: {nombre}")
    clave = RSA.generate(bits)

    # Guardar clave privada
    ruta_privada = f"{base}/{nombre}_privada.pem"
    with open(ruta_privada, 'wb') as f:
        f.write(clave.export_key())

    # Guardar clave pública
    ruta_publica = f"{base}/{nombre}_publica.pem"
    with open(ruta_publica, 'wb') as f:
        f.write(clave.publickey().export_key())

    print(f"    Clave privada → {ruta_privada}")
    print(f"    Clave pública → {ruta_publica}")
    return clave

def cifrar_mensaje(mensaje, ruta_clave_publica):
    """Cifra un mensaje usando la clave pública del destinatario."""
    with open(ruta_clave_publica, 'rb') as f:
        clave_publica = RSA.import_key(f.read())

    cipher = PKCS1_OAEP.new(clave_publica)
    mensaje_cifrado = cipher.encrypt(mensaje.encode())
    return mensaje_cifrado

def descifrar_mensaje(mensaje_cifrado, ruta_clave_privada):
    """Descifra un mensaje usando la clave privada propia."""
    with open(ruta_clave_privada, 'rb') as f:
        clave_privada = RSA.import_key(f.read())

    cipher = PKCS1_OAEP.new(clave_privada)
    mensaje = cipher.decrypt(mensaje_cifrado)
    return mensaje.decode()

# ─── EJECUCIÓN ──────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("   CIFRADO ASIMÉTRICO RSA")
    print("=" * 55)

    # Simular dos personas: Alice (tú) y Bob (compañero)
    print("\n[1] GENERACIÓN DE CLAVES")
    generar_par_claves("alice")
    generar_par_claves("bob")

    # Alice quiere enviarle un mensaje secreto a Bob
    # Alice cifra con la CLAVE PÚBLICA de Bob
    print("\n[2] CIFRADO (Alice → Bob)")
    mensaje_original = "Hola Bob, la contraseña del servidor es: Crypt0_S3gur0!"
    print(f"    Mensaje original: {mensaje_original}")

    ruta_pub_bob = f"{base}/bob_publica.pem"
    mensaje_cifrado = cifrar_mensaje(mensaje_original, ruta_pub_bob)
    print(f"    Mensaje cifrado (hex): {mensaje_cifrado.hex()[:60]}...")

    # Guardar mensaje cifrado
    with open(f"{base}/mensaje_cifrado.bin", 'wb') as f:
        f.write(mensaje_cifrado)

    # Bob descifra con SU CLAVE PRIVADA
    print("\n[3] DESCIFRADO (Bob descifra con su clave privada)")
    with open(f"{base}/mensaje_cifrado.bin", 'rb') as f:
        msg_enc = f.read()

    ruta_priv_bob = f"{base}/bob_privada.pem"
    mensaje_recuperado = descifrar_mensaje(msg_enc, ruta_priv_bob)
    print(f"    Mensaje descifrado: {mensaje_recuperado}")

    if mensaje_original == mensaje_recuperado:
        print("\n[✓] El mensaje fue cifrado y descifrado correctamente.")

    # Intentar descifrar con clave INCORRECTA (clave de Alice)
    print("\n[4] PRUEBA DE SEGURIDAD: Descifrar con clave incorrecta")
    try:
        descifrar_mensaje(msg_enc, f"{base}/alice_privada.pem")
        print("[✗] ERROR: Se descifró con clave incorrecta (no debería pasar).")
    except Exception as e:
        print(f"[✓] Correcto: No se puede descifrar con otra clave. Error: {type(e).__name__}")
