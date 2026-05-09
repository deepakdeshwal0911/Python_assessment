"""Q21. Create a file processing program that handles file not found errors and counts total words, lines, and
characters in a text file."""
def count_file_contents(file_path):
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()

        total_lines = len(lines)
        total_words = sum(len(line.split()) for line in lines)
        total_characters = sum(len(line) for line in lines)

        print(f"Total Lines: {total_lines}")
        print(f"Total Words: {total_words}")
        print(f"Total Characters: {total_characters}")

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
# Example usage:
file_path = 'example.txt'  # Replace with your file path
count_file_contents(file_path)

"""
Output:
Total Lines: 10
Total Words: 50
Total Characters: 300
"""

