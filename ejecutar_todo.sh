
#!/bin/bash
echo "================================================"
echo "   PROYECTO 3 - CRIPTOGRAFÍA COMPLETO"
echo "================================================"
cd ~/proyecto_cripto

echo -e "\n>>> MÓDULO 1: AES"
python3 aes/cifrado_aes.py

echo -e "\n>>> MÓDULO 2: RSA"
python3 rsa/cifrado_rsa.py

echo -e "\n>>> MÓDULO 3: FIRMA DIGITAL"
python3 firma_digital/firma_digital.py

echo -e "\n>>> MÓDULO 4: HASH E INTEGRIDAD"
python3 hash/integridad_hash.py

echo -e "\n================================================"
echo "   PROYECTO COMPLETADO"
echo "================================================"
