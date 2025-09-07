from config import EncryptConfig

class SubstitutionCiphers:
    def __init__(self, config: EncryptConfig):
        self._config = config

    def CaesarCipher(self):
        print("Caesar Cipher Mode")
        key = input("Key (enter int): ")
