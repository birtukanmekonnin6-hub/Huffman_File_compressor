# Huffman File Compressor 
## Introduction 
This project is command-line  file compressor and decompressor in python built around Huffman coding.  It operates on raw bytes rather than assuming text,  so it can compress and restore binary files as well as plain texts. The goal was to work through the mechanics firsthand frequency counting, tree construction, but packing and decoding 
## features 
- Count byete frequencies across the input file 
- Build a Huffman tree using a priority queue with deterministic tie breaking. 
- Generates prefix codes by traversing the tree
- Packs encoded bits into bytes
- write the frequency table into the archive header so decompression doesn't Relay on the original file
- Reconstructs the tree on decompression and restores the file bytes for byte
- Handles the edge cases including empty file and single byte files.
- Rejects invalid signatures, truncated headers and incomplete payload.
## Requirements 
- Python 3
- Standard library only (no external packages)
## Project Structure

```text
Huffman_File_Compressor/
│
├── main.py
├── huffman.py
├── compressor.py
├── decompressor.py
├── generate_tests.py
│
├── tests/
│   ├── empty.txt
│   ├── repeated.txt
│   ├── banana.txt
│   ├── abcd.txt
│   ├── binary.bin
│   └── repetitive.txt
│
├── README.md
└── report.md
```


## How to Run 
Run all commands from the project directory.
1. Compress a file python 
Python main.py compress notes.txt notes.huf
Outputs:
- Original size (bytes)
-Archive size(bytes)
- Space saved (%)
2. Decompress a file 
Python main.py decompress notes.huf restores.txt 
Rebuilds the Huffman tree from the archive header and writes the responsible file.

3. Generate test files 
Python generate_test.py
## Archive Format 
Archive use the HUF1 layout:
1.  HUF1 signature 
2. Number of different byte values 
3. Frequency table 
4. Bit-packed encoded payload 
Because the frequency table travels with the file , another implementation can rebuild the same tree independently. 
## Testing 
Round trip compression abd decompression were run as separate invocation and compared byte for byte across:
- Empty file
- 1000 copies of a single byte
- BANANA-ABCD with equal frequencies 
- Binary data covering all byte values 
- Repetitive text Corrupted archives were also tested to verify detection of bad signatures, incomplete frequency tables, and cut off payload.
## Conclusion 
This build made the practical trade offs of Huffman coding clear. Especially how header overhead affects small or uniform inputs and why bit boundary handling is where decoders usually break.
## Student Information

**Student 1:** Bethlehem Shegaw  
**ID:** UGR/3310/17

**Student 2:** Birtukan Mekonin  
**ID:** UGR/7032/17



