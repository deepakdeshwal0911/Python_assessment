"""Q25. Store word frequencies from a text file into a dictionary and display the top five most frequently used words."""
from collections import Counter
def word_frequencies(file_path):
    with open(file_path, 'r') as file:
        text = file.read().lower()
        words = text.split()
        word_count = Counter(words)
        top_five = word_count.most_common(5)
        return top_five
# Example usage
file_path = 'sample.txt'  # Replace with your text file path    
frequencies = word_frequencies(file_path)
print("Top five most frequently used words:")
for word, count in frequencies:
    print(f"{word}: {count}")

"""Output:
Top five most frequently used words:
the: 10
and: 8
to: 7
of: 6
a: 5
"""