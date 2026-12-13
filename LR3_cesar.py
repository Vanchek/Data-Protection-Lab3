import sys

# Еталонні частоти літер в англійській мові 
ENGLISH_FREQ = [
    8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015,  # A-G
    6.094, 6.966, 0.153, 0.772, 4.025, 2.406, 6.749,   # H-N
    7.507, 1.929, 0.095, 5.987, 6.327, 9.056, 2.758,   # O-U
    0.978, 2.360, 0.150, 1.974, 0.074                  # V-Z
]


def decrypt_with_shift(text: str, shift: int) -> str:
    result = []
    for ch in text:
        if 'A' <= ch <= 'Z':
            result.append(chr((ord(ch) - ord('A') - shift) % 26 + ord('A')))
        elif 'a' <= ch <= 'z':
            result.append(chr((ord(ch) - ord('a') - shift) % 26 + ord('a')))
        else:
            result.append(ch)
    return "".join(result)


def score_text(text: str) -> float:
    score = 0.0
    for ch in text.upper():
        if 'A' <= ch <= 'Z':
            score += ENGLISH_FREQ[ord(ch) - ord('A')]
    return score


def crack_caesar(ciphertext: str) -> str:
    best_shift = 0
    best_score = -1.0

    for shift in range(26):
        candidate = decrypt_with_shift(ciphertext, shift)
        current_score = score_text(candidate)
        if current_score > best_score:
            best_score = current_score
            best_shift = shift

    return decrypt_with_shift(ciphertext, best_shift)


if __name__ == "__main__":
    message = sys.stdin.readline().rstrip("\n")
    print(crack_caesar(message))
