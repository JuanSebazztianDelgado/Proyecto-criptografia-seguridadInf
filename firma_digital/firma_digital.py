
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import os

base     = os.path.expanduser("~/proyecto_cripto")
base_rsa = f"{base}/rsa"
base_fd  = f"{base}/firma_digital"

def firmar_documento(ruta_doc, ruta_clave_privada):
    """Firma un documento con la clave privada del remitente."""
    with open(ruta_clave_privada, 'rb') as f:
        clave_privada = RSA.import_key(f.read())

    with open(ruta_doc, 'rb') as f:
        datos = f.read()

    hash_doc = SHA256.new(datos)
    firma = pkcs1_15.new(clave_privada).sign(hash_doc)

    ruta_firma = f"{base_fd}/documento.sig"
    with open(ruta_firma, 'wb') as f:
        f.write(firma)

    print(f"[+] Documento firmado. Firma guardada en: {ruta_firma}")
    print(f"[i] Hash SHA-256 del documento: {hash_doc.hexdigest()}")
    return firma

def verificar_firma(ruta_doc, ruta_firma, ruta_clave_publica):
    """Verifica la firma digital de un documento."""
    with open(ruta_clave_publica, 'rb') as f:
        clave_publica = RSA.import_key(f.read())

    with open(ruta_doc, 'rb') as f:
        datos = f.read()

    with open(ruta_firma, 'rb') as f:
        firma = f.read()

    hash_doc = SHA256.new(datos)
    print(f"[i] Hash SHA-256 actual del documento: {hash_doc.hexdigest()}")

    try:
        pkcs1_15.new(clave_publica).verify(hash_doc, firma)
        print("[✓] FIRMA VÁLIDA: El documento es auténtico e íntegro.")
        return True
    except (ValueError, TypeError):
        print("[✗] FIRMA INVÁLIDA: El documento fue MODIFICADO o la firma no corresponde.")
        return False

# ─── EJECUCIÓN ──────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("   FIRMA DIGITAL CON RSA + SHA-256")
    print("=" * 55)

    # Crear documento a firmar (Alice lo firma)
    ruta_doc        = f"{base_fd}/contrato.txt"
    ruta_doc_modif  = f"{base_fd}/contrato_modificado.txt"
    ruta_firma      = f"{base_fd}/documento.sig"
    ruta_priv_alice = f"{base_rsa}/alice_privada.pem"
    ruta_pub_alice  = f"{base_rsa}/alice_publica.pem"

    with open(ruta_doc, 'w') as f:
        f.write("CONTRATO DE SERVICIOS\n\nYo, Alice, me comprometo a entregar el "
                "proyecto el día 15 del presente mes por un valor de $5,000 USD.\n"
                "Firmado: Alice")

    print("\n[1] FIRMAR DOCUMENTO")
    firmar_documento(ruta_doc, ruta_priv_alice)

    print("\n[2] VERIFICAR FIRMA — Documento original")
    verificar_firma(ruta_doc, ruta_firma, ruta_pub_alice)

    # Simular modificación maliciosa del documento
    print("\n[3] MODIFICAR EL DOCUMENTO (ataque)")
    with open(ruta_doc, 'r') as f:
        contenido = f.read()

    contenido_modificado = contenido.replace("$5,000 USD", "$50,000 USD")
    with open(ruta_doc_modif, 'w') as f:
        f.write(contenido_modificado)
    print("[!] Documento modificado: se cambió el monto de $5,000 a $50,000")

    print("\n[4] VERIFICAR FIRMA — Documento MODIFICADO")
    verificar_firma(ruta_doc_modif, ruta_firma, ruta_pub_alice)
