"""Writes checks of growing data, computed bit by bit from the definition.

CRC-32 and Adler-32 come from zlib and CRC-16/XMODEM from binascii, which also
prove the slow code here. Byte number i is (i * 131 + 7) mod 256.
"""

import binascii
import os
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ONES = (1 << 64) - 1
KINDS = [
    (32, 0x04C11DB7, 0xFFFFFFFF, True, 0xFFFFFFFF), (32, 0x1EDC6F41, 0xFFFFFFFF, True, 0xFFFFFFFF),
    (32, 0x04C11DB7, 0xFFFFFFFF, False, 0xFFFFFFFF), (16, 0x8005, 0, True, 0), (16, 0x8005, 0xFFFF, True, 0),
    (16, 0x1021, 0, False, 0), (16, 0x1021, 0xFFFF, True, 0xFFFF), (16, 0x1021, 0xFFFF, False, 0),
    (8, 0x07, 0, False, 0), (8, 0x31, 0, True, 0), (64, 0x42F0E1EBA9EA3693, ONES, True, ONES),
    (64, 0x42F0E1EBA9EA3693, 0, False, 0), (24, 0x864CFB, 0xB704CE, False, 0), (15, 0x4599, 0, False, 0),
]


def check(data, width, poly, start, reflected, end):
    state = start
    for byte in data:
        for bit in range(8):
            one = byte >> (bit if reflected else 7 - bit) & 1
            top = state >> (width - 1) & 1
            state = state << 1 & (1 << width) - 1
            if one ^ top:
                state ^= poly
    if reflected:
        state = int(f"{state:0{width}b}"[::-1], 2)
    return state ^ end


with open(os.path.join(HERE, "..", "testdata", "checks.txt"), "w", encoding="ascii") as out:
    for size in list(range(20)) + [255, 256, 1000]:
        data = bytes((at * 131 + 7) % 256 for at in range(size))
        found = [check(data, *kind) for kind in KINDS]
        assert found[0] == zlib.crc32(data) and found[5] == binascii.crc_hqx(data, 0)
        out.write(" ".join(f"{value:016x}" for value in found + [zlib.adler32(data)]) + "\n")
