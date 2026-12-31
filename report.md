# Huffman File Compressor Project Report
## Introduction
For this assignment we built a CLI file compressor and decompressor in python using Huffman coding.  It compresses one file at a time anf restores it in a separate run covering frequency counting, node construction, tree building, prefix-code generation, bit packing and decoding.  We used Python's heapq module for the min heap so merging nodes stays clear and fast.
## 2. Implementation
We split the code into small modules so each stage of the pipeline is easy to debug on its own .
- main.py -- Parses CLI flags and dispatches compression or decompression.
- Huffman.py -- Defines nodes, counts byte frequencies, builds the tree and derives codes.

- compressor.py --Encodes input bytes, packs bits into bytes and writes the archive header and payload.
- decompressor.py --Reads the header, rebuilds the tree, decodes the bitstream and writes the restored.
- generate_tests.py  --Creates the test fixtures. In compression the files is read in binary mode ,each distinct byte gets a leaf node and the two lowest-weight nodes are repeatedly merged until a single root remains. Traversing left gives 0 and 1.
Decompression reads the frequency table back from archive, reconstructs the same tree and walks the bits to emit the original bytes.
## 3. BANANA Huffman Tree
Input: BANANA (6 bytes, no trailing newline).

| Byte | Decimal | Frequency |
| --- | --- | --- |
| A | 65 | 3 |
| B | 66 | 1 |
| N | 78 | 2 |

First merge combines B (1) and N (2) into a (3) node. Next, A (3) and (3) tie on weight, so A goes first under the tie-break rule (byte 65 vs. minimum byte 66 in the B/N subtree):

```text
             (6)
            /   \
         A(3)   (3)
               /   \
             B(1)  N(2)

 ```

The codes generated from the tree are:

| Byte | Path | Code |
|---|---|---|
| A | Left | 0 |
| B | Right → Left | 10 |
| N | Right → Right | 11 |

The codes in the original order are:

10 0 11 0 11 0

After packing the bits from left to right, the payload becomes:

10011011 00000000

In hexadecimal, it is 9B 00. The last seven bits are padding bits.

### Why are the codes prefix-free?

Each byte is represented by a leaf node in the Huffman tree. Since a leaf cannot be an ancestor of another leaf, the code of one byte cannot be the beginning of another byte's code.

This makes it possible for the decoder to identify each byte correctly without using separators between the codes.

## 4. Testing and Results

we tested the program using the required test cases from the assignment. For each valid test, we compressed the file and then decompressed it in a separate run. After that,  compared the original and restored files byte by byte to make sure the contents were exactly the same.

The results are shown below:

| Test | Original Size | Archive Size | Percentage Saved | Verification |
|---|---:|---:|---:|---|
| Empty file | 0 bytes | 7 bytes | N/A | Passed |
| 1,000 copies of A | 1,000 bytes | 15 bytes | 98.50% | Passed |
| BANANA | 6 bytes | 24 bytes | -300% | Passed |
| ABCD | 4 bytes | 28 bytes | -600% | Passed |
| Binary data (0–255) | 256 bytes | 1,691 bytes | -560.55% | Passed |
| BANANA repeated 1,000 times | 6,000 bytes | 1,156 bytes | 80.73% | Passed |

For the empty file, the archive contains only the signature and the distinct byte count, so its total size is 7 bytes.

For the repeated A test, there is only one distinct byte. Because of this, the program does not need to write an encoded payload. The decoder uses the stored frequency to restore all 1,000 bytes.

For ABCD, all four bytes have the same frequency. The program follows the specified tie-breaking rule, and the packed payload is one byte with the hexadecimal value 1B.

we also tested binary data containing all byte values from 0 to 255 to check whether the program could handle values such as zero and line feeds correctly.

### Damaged Archive Tests

we also ran three separate tests to check how the program handles damaged archives:
 1. Changed the HUF1 signature to an invalid value.
2. Removed a required frequency table line.
3. Removed the final payload byte from the BANANA archive.

In all three cases, the program reported an error instead of reporting a successful decompression.

## 5. Why Do the Two BANANA Tests Have Different Savings?

The first BANANA test contains only 6 bytes. However, the archive also needs to store the signature, distinct byte count and frequency table. Because the original file is very small, the header takes up more space than the actual data. This is why the archive becomes 24 bytes and the percentage saved is negative.

In the second test, BANANA is repeated 1,000 times, making the original file 6,000 bytes. The frequency table is still written only once, but the encoded data represents the repeated content using fewer bits.

This makes the archive much smaller compared to the original file, giving 80.73% savings.

From these two tests, I understood that Huffman compression is more useful when the input contains enough data to make up for the space used by the archive header.

## 6. Time Complexity and Memory Analysis

Let n be the total number of input bytes and k be the number of distinct byte values, where 0 <= k <= 256.

### Time Complexity

- **Frequency counting:** The program reads each byte once and counts how many times it appears. This takes O(n) time.
- **Tree construction:** The program uses a priority queue to select and merge the two nodes with the lowest frequencies. Since there are k - 1 merges and each heap operation takes O(log k), the total time is O(k log k).
- **Code generation:** The program traverses the Huffman tree to generate codes for each distinct byte. This takes O(k) time because the tree contains at most 2k - 1 nodes.
- **Encoding and decoding:** The time depends on the number of bits processed during encoding and the number of original bytes restored during decoding.

### Memory Complexity

The frequency table always contains 256 entries, so it uses constant space.

The Huffman tree contains at most 2k - 1 nodes. The code table also stores codes for the distinct byte values.

Therefore, the additional memory used by the tree and code table is O(k).

Since the program also stores the input and encoded data in memory, the overall memory complexity is O(n + k).

### Effect of the Data Structure on Merging

we used Python's heapq priority queue because it makes selecting the two nodes with the lowest frequencies easier and faster.

Each time a node is removed or added, the operation takes O(log k) time.

If we had used a sorted list instead, finding and inserting nodes could take more time because the list might need to be searched or its elements shifted.

Using a priority queue therefore makes the tree construction more efficient.

## 7. Conclusion

After completing this project, we understood better how Huffman coding works and how it can be used to compress files.

we learned how to count byte frequencies, build a binary tree, generate binary codes and pack the encoded bits into bytes.

we also understood the importance of storing the frequency table in the archive because it allows the decoder to rebuild the same tree without needing the original file.

Finally, testing different types of files helped us check that the program could handle normal text, binary data, empty files and repetitive content while restoring the original data correctly.