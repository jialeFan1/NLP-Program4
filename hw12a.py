import numpy as np

# Define the corpus
corpus = [
    "CADC",
    "DAAB",
    "BBAC",
    "ADCB",
    "ABDD"
]

# Preprocess the corpus by adding begin (^) and end ($) sentence symbols
corpus = ["^" + sentence + "$" for sentence in corpus]

# Initialize dictionaries to count characters and bigrams
char_counts = {}
bigram_counts = {}
unique_chars = set()

# Populate unique characters set and count occurrences of characters and bigrams
for sentence in corpus:
    for i in range(len(sentence)):
        char = sentence[i]
        unique_chars.add(char)
        char_counts[char] = char_counts.get(char, 0) + 1
        if i < len(sentence) - 1:
            bigram = sentence[i:i+2]
            bigram_counts[bigram] = bigram_counts.get(bigram, 0) + 1

# List of all unique characters sorted for consistent indexing
unique_chars = sorted(list(unique_chars))

# Initialize the probability matrix
V = len(unique_chars)
probability_matrix = np.zeros((V, V))

# Fill the probability matrix with base case probabilities
for i, char1 in enumerate(unique_chars):
    for j, char2 in enumerate(unique_chars):
        bigram = char1 + char2
        bigram_count = bigram_counts.get(bigram, 0)  # Base case: directly use the count
        char_count = char_counts.get(char1, 0)
        probability = bigram_count / char_count if char_count > 0 else 0
        probability_matrix[i, j] = probability

# Display the probability matrix
print("Bigram Probability Matrix (Base Case):")
print(probability_matrix)

# Optional: Display mapping of indices to characters for clarity
print("\nIndex to Character Mapping:")
for i, char in enumerate(unique_chars):
    print(f"{i}: {char}")
