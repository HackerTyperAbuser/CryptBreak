from dataclasses import dataclass
from typing import Tuple, Optional

@dataclass
class EncryptConfig():
    encrypt: bool

@dataclass
class TextData():
    plaintext: str
    ciphertext: str
    key: str
