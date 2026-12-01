"""Python port of the demo's hash32/score, so figures match the page."""
MASK = 0xFFFFFFFF


def imul(a, b):
    return (a * b) & MASK


def hash32(s):
    h = 2166136261
    for ch in s:
        h ^= ord(ch)
        h = imul(h, 16777619)
    h ^= h >> 16; h = imul(h, 0x85EBCA6B)
    h ^= h >> 13; h = imul(h, 0xC2B2AE35)
    h ^= h >> 16
    return h


def score(key, server):
    return (hash32(key + "\0" + server) + 0.5) / 4294967296


def owner(key, servers):
    return max(servers, key=lambda s: (score(key, s), s))
