import argparse

from services.EncodingService import EncodingService


def buildParser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Automated python3 script for breaking cryptography ciphers",
            epilog=(
                "Example:\n"
                " python3 cryptbreak.py --substitute=caesar --decrypt\n"
                " python3 cryptbreak.py --encoding=base64 --encrypt\n"
            ),
            formatter_class=argparse.RawDescriptionHelpFormatter)
    
    # CIPHERS
    parser.add_argument("--substitute", metavar="CIPHER", help="Using Substition Ciphers Mode")
    parser.add_argument("--encoding", metavar="ENCODING", type=str, help="Specify encoding (e.g: base64, url...)")
    
    group = parser.add_mutually_exclusive_group(required=True)

    group.add_argument("-e", "--encode", action="store_true", help="Encode input")
    group.add_argument("-d", "--decode", action="store_true", help="Decode input")
    # Encrypting/Decrypting values
    # common.add_argument("-d", "--decrypt")
    # common.add_argument("-e", "--encrpyt")
    # common.add_argument("-k", "--key")

    return parser

def main():
    args = buildParser().parse_args()

    encodingMode = args.encoding
    encodeService = EncodingService(encodingMode)

    if args.encode:
        encodeService.encode()
    if args.decode:
        encodeService.decode()

    return 0

if __name__ == "__main__":
    main()