
from huffman import count_frequencies, build_tree, generate_codes


def compress_file(input_path, output_path):
    try:
        with open(input_path, "rb") as file:
            data = file.read()

    except OSError as error:
        raise ValueError(f"Cannot read input file: {error}")

    frequencies = count_frequencies(data)

    root = build_tree(frequencies)
    codes = generate_codes(root)

    # Create the archive header.
    distinct_count = sum(1 for f in frequencies if f > 0)

    header = bytearray()
    header.extend(b"HUF1\n")
    header.extend(f"{distinct_count}\n".encode("ascii"))

    for byte, frequency in enumerate(frequencies):
        if frequency > 0:
            line = f"{byte} {frequency}\n"
            header.extend(line.encode("ascii"))

    # Encode and pack bits.
    payload = bytearray()
    current_byte = 0
    bit_count = 0

    for byte in data:
        code, length = codes[byte]

        for position in range(length - 1, -1, -1):
            bit = (code >> position) & 1

            current_byte = (current_byte << 1) | bit
            bit_count += 1

            if bit_count == 8:
                payload.append(current_byte)
                current_byte = 0
                bit_count = 0

    # Pad unused low bits with zeros.
    if bit_count > 0:
        current_byte <<= (8 - bit_count)
        payload.append(current_byte)

    archive = bytes(header) + bytes(payload)

    try:
        with open(output_path, "wb") as file:
            file.write(archive)

    except OSError as error:
        raise ValueError(f"Cannot write archive: {error}")

    original_size = len(data)
    archive_size = len(archive)

    print("\nCompression completed successfully!")
    print(f"Original size: {original_size} bytes")
    print(f"Archive size: {archive_size} bytes")

    if original_size == 0:
        print("Percentage saved: N/A")
    else:
        saved = 100 * (1 - archive_size / original_size)
        print(f"Percentage saved: {saved:.2f}%")
