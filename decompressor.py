
from huffman import build_tree, generate_codes


def read_header(file):
    def read_line():
        line = file.readline()

        if not line.endswith(b"\n"):
            raise ValueError("Incomplete archive header.")

        try:
            return line[:-1].decode("ascii")
        except UnicodeDecodeError:
            raise ValueError("Invalid header encoding.")

    if file.readline() != b"HUF1\n":
        raise ValueError("Invalid archive signature.")

    count_text = read_line()

    if not count_text.isdigit():
        raise ValueError("Invalid distinct byte count.")

    if len(count_text) > 1 and count_text.startswith("0"):
        raise ValueError("Invalid decimal representation.")

    distinct_count = int(count_text)

    if not 0 <= distinct_count <= 256:
        raise ValueError("Invalid distinct byte count.")

    frequencies = [0] * 256
    previous_byte = -1

    for _ in range(distinct_count):
        line = read_line()
        parts = line.split(" ")

        if len(parts) != 2:
            raise ValueError("Invalid frequency table entry.")

        byte_text, frequency_text = parts

        if not byte_text.isdigit() or not frequency_text.isdigit():
            raise ValueError("Invalid frequency table entry.")

        if ((len(byte_text) > 1 and byte_text.startswith("0"))
                or (len(frequency_text) > 1
                    and frequency_text.startswith("0"))):
            raise ValueError("Invalid decimal representation.")

        byte = int(byte_text)
        frequency = int(frequency_text)

        if not 0 <= byte <= 255 or frequency <= 0:
            raise ValueError("Invalid byte or frequency.")

        if byte <= previous_byte:
            raise ValueError("Frequency table is not in ascending order.")

        frequencies[byte] = frequency
        previous_byte = byte

    return frequencies


def decode_payload(payload, frequencies):
    root = build_tree(frequencies)

    total_bytes = sum(frequencies)

    if root is None:
        if payload:
            raise ValueError("Unexpected payload in empty archive.")
        return b""

    if root.is_leaf():
        if payload:
            raise ValueError("Unexpected payload for single-byte archive.")

        return bytes([root.byte]) * total_bytes

    codes = generate_codes(root)

    # Calculate the exact number of meaningful bits expected.
    expected_bits = sum(
        frequencies[byte] * codes[byte][1]
        for byte in range(256)
        if frequencies[byte] > 0
    )

    expected_payload_size = (expected_bits + 7) // 8

    if len(payload) != expected_payload_size:
        raise ValueError("Payload size is incorrect or incomplete.")

    # Check that unused padding bits are zero.
    padding = (8 - expected_bits % 8) % 8

    if padding:
        mask = (1 << padding) - 1

        if payload[-1] & mask:
            raise ValueError("Invalid payload padding.")

    result = bytearray()
    actual_frequencies = [0] * 256
    current = root
    processed_bits = 0

    for packed_byte in payload:
        for position in range(7, -1, -1):

            if processed_bits == expected_bits:
                break

            bit = (packed_byte >> position) & 1
            processed_bits += 1

            if bit == 0:
                current = current.left
            else:
                current = current.right

            if current is None:
                raise ValueError("Invalid payload path.")

            if current.is_leaf():
                result.append(current.byte)
                actual_frequencies[current.byte] += 1

                if len(result) > total_bytes:
                    raise ValueError("Decoded too many bytes.")

                current = root

    if processed_bits != expected_bits:
        raise ValueError("Payload ended before decoding completed.")

    if current is not root:
        raise ValueError("Incomplete Huffman code.")

    if len(result) != total_bytes:
        raise ValueError("Decoded byte count does not match header.")

    if actual_frequencies != frequencies:
        raise ValueError("Decoded frequencies do not match header.")

    return bytes(result)


def decompress_file(input_path, output_path):
    try:
        with open(input_path, "rb") as file:
            frequencies = read_header(file)
            payload = file.read()

        restored_data = decode_payload(payload, frequencies)

        # Write only after successful validation.
        with open(output_path, "wb") as file:
            file.write(restored_data)

        print("\nDecompression completed successfully!")
        print(f"Restored size: {len(restored_data)} bytes")

    except (OSError, ValueError) as error:
        raise ValueError(f"Decompression failed: {error}")
