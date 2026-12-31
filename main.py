
import sys

from compressor import compress_file
from decompressor import decompress_file


def main():
    if len(sys.argv) != 4:
        print("Usage:")
        print("  python main.py compress input_file output_file")
        print("  python main.py decompress input_file output_file")
        return 1

    operation = sys.argv[1]
    input_path = sys.argv[2]
    output_path = sys.argv[3]

    if input_path == output_path:
        print("Error: Input and output files must be different.")
        return 1

    try:
        if operation == "compress":
            compress_file(input_path, output_path)

        elif operation == "decompress":
            decompress_file(input_path, output_path)

        else:
            print("Error: Unknown operation.")
            return 1

    except ValueError as error:
        print(f"Error: {error}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
