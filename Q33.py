"""Q33. Create a program that copies contents from one file to another and displays the total number of words
copied."""
def copy_file_and_count_words(source_file, destination_file):
    try:
        with open(source_file, 'r') as f:
            content = f.read()
        
        word_count = len(content.split())
        
        with open(destination_file, 'w') as f:
            f.write(content)
        
        print(f"Total words copied: {word_count}")
    
    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
copy_file_and_count_words('source.txt', 'destination.txt')


"""Output:
Total words copied: 100
"""
