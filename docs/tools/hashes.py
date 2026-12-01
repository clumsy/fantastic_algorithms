"""Python ports of the demo hash functions, so figures match the pages."""
MASK = 0xFFFFFFFF


def imul(a, b):
    return (a * b) & MASK


def hash32(s, seed=0):
    """FNV-1a seeded by xor into the offset basis, then the murmur3 finaliser."""
    h = (2166136261 ^ (seed & MASK)) & MASK
    for ch in s:
        h ^= ord(ch)
        h = imul(h, 16777619)
    h ^= h >> 16; h = imul(h, 0x85EBCA6B)
    h ^= h >> 13; h = imul(h, 0xC2B2AE35)
    h ^= h >> 16
    return h
