
## Descripción General

Este proyecto implementa los principios fundamentales de la criptografía moderna, 
abarcando cifrado simétrico (AES), cifrado asimétrico (RSA), firma digital y 
verificación de integridad mediante funciones hash (SHA-256).

El objetivo es demostrar de forma práctica cómo funcionan estos algoritmos, 
sus casos de uso reales y cómo protegen la confidencialidad, autenticidad 
e integridad de la información.

---

## Entorno de Trabajo

| Componente        | Detalle                        |
|-------------------|--------------------------------|
| Sistema Operativo | Kali Linux                     |
| Lenguaje          | Python 3                       |
| Librerías         | PyCryptodome, cryptography     |

---

## Estructura del Proyecto

proyecto_cripto/
├── aes/
│   ├── cifrado_aes.py             # Cifrado/descifrado AES-CBC
│   ├── clave_secreta.key          # Clave AES generada (256 bits)
│   ├── credenciales.enc           # Archivo cifrado
│   └── credenciales_recuperadas.txt
├── rsa/
│   ├── cifrado_rsa.py             # Cifrado/descifrado RSA
│   ├── alice_privada.pem          # Clave privada de Alice
│   ├── alice_publica.pem          # Clave pública de Alice
│   ├── bob_privada.pem            # Clave privada de Bob
│   ├── bob_publica.pem            # Clave pública de Bob
│   └── mensaje_cifrado.bin        # Mensaje cifrado RSA
├── firma_digital/
│   ├── firma_digital.py           # Firma y verificación digital
│   ├── contrato.txt               # Documento original
│   ├── contrato_modificado.txt    # Documento alterado (prueba)
│   └── documento.sig              # Firma digital generada
├── hash/
│   ├── integridad_hash.py         # Verificación de integridad SHA-256
│   └── hashes_registrados.json    # Base de datos de hashes
├── archivos_prueba/
│   ├── credenciales.txt           # Archivo de prueba para AES
│   ├── informe.txt                # Archivo de prueba para hash
│   └── config.cfg                 # Archivo de prueba para hash
├── ejecutar_todo.sh               # Script para ejecutar todo el proyecto
└── README.md

---

## Instalación y Configuración

### 1. Clonar el repositorio
```bash
git clone git@github.com:TuUsuario/proyecto-criptografia-seguridad.git
cd proyecto-criptografia-seguridad
```
### 2. Instalar dependencias
```bash
pip install pycryptodome cryptography
```

### 3. Ejecutar el proyecto completo
```bash
chmod +x ejecutar_todo.sh
./ejecutar_todo.sh
```

---

##  Módulo 1 — Cifrado Simétrico AES

### ¿Cómo funciona?
AES (Advanced Encryption Standard) es un algoritmo de cifrado simétrico, 
lo que significa que usa la **misma clave** para cifrar y descifrar.

- Se usa el modo **CBC (Cipher Block Chaining)**
- Clave de **256 bits** generada aleatoriamente
- Se genera un **IV (Vector de Inicialización)** aleatorio por cada cifrado
- El IV se almacena junto al archivo cifrado (primeros 16 bytes)

### Diagrama de flujo

[Archivo original] + [Clave 256 bits] + [IV aleatorio]
↓
[AES-CBC Encrypt]
↓
[IV (16 bytes)] + [Datos cifrados]  →  archivo.enc

### Resultado esperado

==================================================
CIFRADO SIMÉTRICO AES - Modo CBC
[+] Clave de 256 bits generada y guardada en: .../clave_secreta.key
[CIFRADO]
[+] Archivo cifrado guardado en: .../credenciales.enc
[i] IV usado (hex): 3a9f2c1d8b4e7f06a2c5d9e1b3f8a0c4
[DESCIFRADO]
[+] Archivo descifrado guardado en: .../credenciales_recuperadas.txt
[VERIFICACIÓN]
[✓] El archivo recuperado es IDÉNTICO al original.
[CONTENIDO RECUPERADO]
Usuario: admin
Contraseña: S3cur3P@ss123
Servidor: 192.168.1.100
Base de datos: produccion_db
---

## Módulo 2 — Cifrado Asimétrico RSA

### ¿Cómo funciona?
RSA usa un par de claves matemáticamente relacionadas:
- **Clave pública:** para cifrar (se comparte libremente)
- **Clave privada:** para descifrar (solo el propietario la tiene)

El escenario simula comunicación entre **Alice** y **Bob**:
1. Alice cifra un mensaje con la **clave pública de Bob**
2. Solo Bob puede descifrarlo con su **clave privada**

### Resultado esperado
=======================================================
CIFRADO ASIMÉTRICO RSA
[1] GENERACIÓN DE CLAVES
[+] Generando par de claves RSA de 2048 bits para: alice
Clave privada → .../alice_privada.pem
Clave pública → .../alice_publica.pem
[+] Generando par de claves RSA de 2048 bits para: bob
...
[2] CIFRADO (Alice → Bob)
Mensaje original: Hola Bob, la contraseña del servidor es: Crypt0_S3gur0!
Mensaje cifrado (hex): 3f8a2c1d9b4e7f06a2c5d9e1b3f8a0c4...
[3] DESCIFRADO (Bob descifra con su clave privada)
Mensaje descifrado: Hola Bob, la contraseña del servidor es: Crypt0_S3gur0!
[✓] El mensaje fue cifrado y descifrado correctamente.
[4] PRUEBA DE SEGURIDAD: Descifrar con clave incorrecta
[✓] Correcto: No se puede descifrar con otra clave. Error: ValueError

---

##  Módulo 3 — Firma Digital

### ¿Cómo funciona?
La firma digital garantiza **autenticidad** e **integridad**:
1. Se calcula el **hash SHA-256** del documento
2. Ese hash se **cifra con la clave privada** del firmante → firma
3. Para verificar: se recalcula el hash y se compara con la firma descifrada con la **clave pública**

Si el documento es modificado aunque sea en un solo carácter, el hash cambia y la firma falla.

### Resultado esperado

=======================================================
FIRMA DIGITAL CON RSA + SHA-256
[1] FIRMAR DOCUMENTO
[+] Documento firmado. Firma guardada en: .../documento.sig
[i] Hash SHA-256 del documento: e3b0c44298fc1c149afb...
[2] VERIFICAR FIRMA — Documento original
[i] Hash SHA-256 actual del documento: e3b0c44298fc1c149afb...
[✓] FIRMA VÁLIDA: El documento es auténtico e íntegro.
[3] MODIFICAR EL DOCUMENTO (ataque)
[!] Documento modificado: se cambió el monto de $5,000 a $50,000
[4] VERIFICAR FIRMA — Documento MODIFICADO
[i] Hash SHA-256 actual del documento: 9f86d081884c7d659a2f...
[✗] FIRMA INVÁLIDA: El documento fue MODIFICADO o la firma no corresponde.

---

## Módulo 4 — Funciones Hash e Integridad

### ¿Cómo funciona?
SHA-256 genera un "huella digital" de 256 bits de cualquier archivo.  
Cualquier cambio mínimo en el archivo produce un hash completamente diferente.

**Usos reales:** verificación de descargas, contraseñas, certificados digitales, blockchain.

### Resultado esperado

=======================================================
FUNCIONES HASH Y VERIFICACIÓN DE INTEGRIDAD
[1] CALCULAR HASHES ORIGINALES
[+] credenciales.txt: 9f86d081884c7d659a2feaa0...
[+] informe.txt:      e3b0c44298fc1c149afbf4c8...
[+] config.cfg:       a87ff679a2f3e71d9181a67b...
[+] Base de datos de hashes guardada en: .../hashes_registrados.json
[2] PRIMERA VERIFICACIÓN — Sin cambios
[✓] ÍNTEGRO:   credenciales.txt
[✓] ÍNTEGRO:   informe.txt
[✓] ÍNTEGRO:   config.cfg
Resumen: 3 íntegros, 0 alterados/ausentes
[3] MODIFICAR UN ARCHIVO (simular alteración)
[!] informe.txt fue modificado.
[4] SEGUNDA VERIFICACIÓN — Después de modificación
[✓] ÍNTEGRO:   credenciales.txt
[✗] ALTERADO:  informe.txt
Hash original: e3b0c44298fc1c149afbf4c8...
Hash actual:   d2a84f4b8b650937ec8f73cd...
[✓] ÍNTEGRO:   config.cfg
Resumen: 2 íntegros, 1 alterados/ausentes

---

## Conceptos Clave

| Concepto | Descripción |
|---|---|
| **AES** | Cifrado simétrico, misma clave para cifrar/descifrar |
| **RSA** | Cifrado asimétrico, clave pública/privada |
| **SHA-256** | Función hash, genera huella digital del archivo |
| **IV** | Vector de inicialización, evita patrones en el cifrado |
| **Firma Digital** | Garantiza autenticidad e integridad del documento |
| **PKI** | Infraestructura de clave pública |

---

##  Herramientas Utilizadas

- **Python 3** — Lenguaje principal
- **PyCryptodome** — Implementación de AES y RSA
- **cryptography** — Biblioteca criptográfica adicional
- **Kali Linux** — Sistema operativo

---

## Consideraciones de Seguridad

- Las claves privadas (`.pem`) **nunca deben compartirse**
- El archivo `clave_secreta.key` debe almacenarse de forma segura
- Este proyecto es de carácter **educativo**
- En producción se recomienda usar tamaños de clave RSA de mínimo **4096 bits**
