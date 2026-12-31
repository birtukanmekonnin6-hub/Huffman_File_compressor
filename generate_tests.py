
from pathlib import Path

test_folder = Path("tests")
test_folder.mkdir(exist_ok=True)

# 1. Empty file
(test_folder / "empty.bin").write_bytes(b"")

# 2. One repeated byte
(test_folder / "repeated_A.bin").write_bytes(b"A" * 1000)

# 3. BANANA
(test_folder / "banana.bin").write_bytes(b"BANANA")

# 4. Equal frequencies
(test_folder / "abcd.bin").write_bytes(b"ABCD")

# 5. All possible byte values
(test_folder / "all_bytes.bin").write_bytes(bytes(range(256)))

# 6. Repetitive BANANA
(test_folder / "repetitive_banana.bin").write_bytes(
    b"BANANA" * 1000
)

print("All test files created successfully!")

for path in sorted(test_folder.iterdir()):
    print(path.name, path.stat().st_size, "bytes")
