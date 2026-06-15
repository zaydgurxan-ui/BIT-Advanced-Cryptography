import random

def generate_random_sequence(length):
    sequence = [random.randint(0, 1) for _ in range(length)]
    return sequence

print("=== RANDOM BINARY SEQUENCE ===")
seq = generate_random_sequence(20)
print(seq)
