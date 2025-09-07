import base64
from urllib.parse import quote, quote_plus, unquote_plus

class EncodingService:
    def __init__(self, encodingMode: str):
        self._encodingMode = encodingMode.lower()

    def encode(self) -> str:
        try: 
            if self._encodingMode == "base64":
                return self.encodeBase64()
            elif self._encodingMode == "url":
                return self.encodeUrl()
            else:
                raise TypeError()
        except TypeError:
            print(f"Unsupported encoding: {self._encodingMode}")
        except Exception:
            print(f"An error occured when trying to encode {self._encodingMode}")

    def decode(self) -> str:
        try:
            if self._encodingMode == "base64":
                return self.decodeBase64()
            elif self._encodingMode == "url":
                return self.decodeUrl()
            else: 
                raise TypeError()
        except TypeError:
            print(f"(error) Unsupported encoding: {self._encodingMode}")
        except Exception:
            print(f"(error) An error occured while trying to decode {self._encodingMode}")

    def encodeBase64(self) -> bool:
        inputString = input("(Base64) Encode: ")
        print(f'(Base64) Output: {base64.b64encode(inputString.encode("utf-8")).decode("ascii")}')
        return 0
    
    def decodeBase64(self) -> bool:
        try:
            inputString = input("(Base64) Decode: ")
            print(f'(Base64) Output: {base64.b64decode(inputString.encode("ascii")).decode("utf-8")}')
            return 0
        except Exception as e:
            raise ValueError(f"Invalid Base64 input: {e}")
        
    def encodeUrl(self):
        inputString = input("(Url) Encode: ")
        print("Url Encoding Style")
        print("[1] Query paramter style (spaces -> '+')")
        print("[2] Path style (spaces -> '%20')")
        encodingStyle = input("Choose [1] or [2]: ").strip()

        if encodingStyle == "1":
            print(f'(Url) Output: {quote_plus(inputString, encoding="utf-8", errors="strict")}')
        elif encodingStyle == "2":
            print(f'(Url) Output: {quote(inputString, safe="", encoding="utf-8", errors="strict")}')
        else:
            print("(error) Invalid choice, defaulting to [1].")
            print(f'(Url) Output: {quote_plus(inputString, encoding="utf-8", errors="strict")}')
        return 0

    def decodeUrl(self):
        inputString = input("(Url) Decode: ")
        print(f'(Url) {unquote_plus(inputString, encoding="utf-8", errors="strict")}')
        return 0