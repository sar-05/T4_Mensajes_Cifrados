# Tarea 4

## Pistas

- Hay dos técnicas usadas: esteganografía LSB en imágenes PNG y metadatos
  EXIF/tEXt en imágenes JPEG/PNG.
- Las palabras clave (passphrases) están ocultas: una en un campo tEXt de un
  PNG, otra en ImageDescription EXIF de un JPEG y la tercera dentro de los bits
  LSB de un PNG.
- Los párrafos cifrados están guardados así: dos como mensajes LSB en PNG y uno
  como texto (base64) en ImageDescription EXIF de un JPEG.
- Para descifrar: extraigan primero las tres palabras clave; cada palabra se
  convierte en la clave Fernet usando PBKDF2(SHA256) con la sal fija usada por el
  equipo (la misma sal con que se derivó la clave). Con esa clave Fernet se
  descifra el ciphertext extraído.
- Señales prácticas: busca el campo tEXt llamado "secret_word" en PNG
  - Revisa ImageDescription en JPEG
  - Para LSB, lee los 1 bits menos significativos de los componentes RGBA hasta
    encontrar el terminador 0x00 0x00.
- Si un ciphertext aparece codificado en base64 en EXIF, decodifícalo antes de
  descifrar con Fernet.
- Confirmen que las imágenes que leen son exactamente las mismas que se
  subieron al Teams
- Para EXIF que contiene base64: deben decodificar antes de pasar a Fernet.

## Imágenes con menor tiempo de descarga

- pic 1
- pic 2
- pic 3
- pic 7
- pic 8

## Imágenes con mayor tiempo de descarga

- pic 4
- pic 5
- pic 6

## Hallazgos

De pic7.jpeg se encontró de análisis exif un posible mensaje codificado/cifrado:
ImageDescription (270): Z0FBQUFBQm8tVkJGWi1nRncyQW50NGlxS05VbENtNVBUMHEwR1diQ3Y2RFVsMVZYbE5aTWJuYUcyQ3hWX1NoOUY1LUF3aEVBSHUtUjN1dlo2dHNwSG1lRVEweEp3T2UweWJ5RGRVZmVubUhGcFU5TlJPVFZ5YVgyaHNFWmN4N2lwX19oRzlTWVltZjR3a0wzeTdnSWlvZlRLYVdFdWNrXzFrTFRrWjQzQUxpS2RtQjFUcWo3b1U5VTJoaFdpUXd5X1VDWl9kY29SbW1l

De pic8.jpeg se encontró una palabra clave:
ImageDescription (270): informacion

De pic3.png se encontró una palabra clave:
secret_word:ciberseguridad

De pic6.png se encontró una palabra clave:
Posible mensaje en el pixel (25,0) de lab_copy/pic6.png: prenvencion

Se encontró un posible mensaje cifrado en pic5.png:
Posible mensaje en el pixel (371,0) de lab_copy/pic5.png: gAAAAABo-VBFV5P94-zII2cQflursqpwBACu6AZX4vCIz7uyXR8Eew96zh37nyP-JWlTHwy8TxMZsh0UDbv49tEAHRLJeiox_eT8TWJlb8j1b4eSbt_kJGB8nWZtl-R6IkNwys6n1XQshhSvEovh6t1CUZHfFT9N_VZphfPYVtxgUHe89qgFae4=

Se encontró un posible mensaje cifrado en pic2.png:
Posible mensaje en el pixel (411,0) de lab_copy/pic2.png: gAAAAABo-VBF3sGDnzkfXBcg8HCt1ICXMBQEUVnN1oVYhRvLhcM787DQcAh7g6VIdqVpX8yeFC21HRJVQXTE0RfNlGCjick95PfQq4y8XRnNHaIb5jPwU-GVkmi_YKJSt5bOIIrZNXymZZRoMbghHgyV5JcVmUYdpl4Hwifs3yOeaodZEIfOVBuxPyEerCizTR6hcGxXLaht
