
import heapq


class Node:
    def __init__(self, byte=None, frequency=0, left=None, right=None):
        self.byte = byte
        self.frequency = frequency
        self.left = left
        self.right = right

        if byte is not None:
            self.min_byte = byte
        else:
            self.min_byte = min(left.min_byte, right.min_byte)

    def is_leaf(self):
        return self.left is None and self.right is None


def count_frequencies(data):
    frequencies = [0] * 256

    for byte in data:
        frequencies[byte] += 1

    return frequencies


def build_tree(frequencies):
    heap = []
    serial = 0

  
    for byte, frequency in enumerate(frequencies):
        if frequency > 0:
            node = Node(byte=byte, frequency=frequency)

            heapq.heappush(
                heap,
                (frequency, byte, serial, node)
            )
            serial += 1

    if not heap:
        return None

  
    while len(heap) > 1:
        freq1, min1, _, left = heapq.heappop(heap)
        freq2, min2, _, right = heapq.heappop(heap)

        parent = Node(
            frequency=freq1 + freq2,
            left=left,
            right=right
        )

        heapq.heappush(
            heap,
            (
                parent.frequency,
                parent.min_byte,
                serial,
                parent
            )
        )
        serial += 1

    return heap[0][3]


def generate_codes(root):
    codes = {}

    if root is None:
        return codes

    def traverse(node, code, length):
        if node.is_leaf():
            codes[node.byte] = (code, length)
            return

        traverse(node.left, code << 1, length + 1)

        traverse(
            node.right,
            (code << 1) | 1,
            length + 1
        )

    traverse(root, 0, 0)

    return codes

