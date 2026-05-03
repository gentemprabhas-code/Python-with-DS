# bitOps.py

# check bit state (0 or 1)
def bitState(num, pos):
    return (num >> pos) & 1


# toggle single bit
def bitToggle(num, pos):
    return num ^ (1 << pos)


# toggle 4 bits (nibble)
def nibbleToggle(num, pos):
    return num ^ (0b1111 << pos)


# left rotate
def leftRotate(num, nbits):
    bits = num.bit_length()
    return ((num << nbits) | (num >> (bits - nbits))) & ((1 << bits) - 1)


# right rotate
def rightRotate(num, nbits):
    bits = num.bit_length()
    return ((num >> nbits) | (num << (bits - nbits))) & ((1 << bits) - 1)