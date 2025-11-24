import base64

from cryptography.exceptions import InvalidSignature
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def __derive_fernet_key(password: str, salt: bytes = b"fixed_salt_01") -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=100000)
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))


def __descipher_fernet(key, cipher):
    fernet = Fernet(key)
    msg = fernet.decrypt(cipher)
    return msg.decode()


def __main():
    ciphers = [
        "gAAAAABo-VBFV5P94-zII2cQflursqpwBACu6AZX4vCIz7uyXR8Eew96zh37nyP-JWlTHwy8TxMZsh0UDbv49tEAHRLJeiox_eT8TWJlb8j1b4eSbt_kJGB8nWZtl-R6IkNwys6n1XQshhSvEovh6t1CUZHfFT9N_VZphfPYVtxgUHe89qgFae4=",
        "gAAAAABo-VBF3sGDnzkfXBcg8HCt1ICXMBQEUVnN1oVYhRvLhcM787DQcAh7g6VIdqVpX8yeFC21HRJVQXTE0RfNlGCjick95PfQq4y8XRnNHaIb5jPwU-GVkmi_YKJSt5bOIIrZNXymZZRoMbghHgyV5JcVmUYdpl4Hwifs3yOeaodZEIfOVBuxPyEerCizTR6hcGxXLaht",
    ]

    b64_string = "Z0FBQUFBQm8tVkJGWi1nRncyQW50NGlxS05VbENtNVBUMHEwR1diQ3Y2RFVsMVZYbE5aTWJuYUcyQ3hWX1NoOUY1LUF3aEVBSHUtUjN1dlo2dHNwSG1lRVEweEp3T2UweWJ5RGRVZmVubUhGcFU5TlJPVFZ5YVgyaHNFWmN4N2lwX19oRzlTWVltZjR3a0wzeTdnSWlvZlRLYVdFdWNrXzFrTFRrWjQzQUxpS2RtQjFUcWo3b1U5VTJoaFdpUXd5X1VDWl9kY29SbW1l"

    decoded_bytes = base64.b64decode(b64_string)
    ciphers.append(decoded_bytes.decode("utf-8"))

    keys = ["ciberseguridad", "informacion", "prenvencion"]

    for key in keys:
        for cipher in ciphers:
            try:
                fernet_key = __derive_fernet_key(key)
                print(__descipher_fernet(fernet_key, cipher))
            except (InvalidSignature, InvalidToken):
                continue


if __name__ == "__main__":
    __main()
