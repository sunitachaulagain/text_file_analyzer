# word_count_tool.py
from collections import Counter
import string

def analyze_file(file_path):
    try:
        # read file content
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
            lines = text.splitlines()      # split text into lines


        # total counts
        num_lines = len(lines)
        words = text.split()
        num_words = len(words)
        num_chars = len(text)

        # clean words (remove punctuation and lowercase)
        words_cleaned = [word.strip(string.punctuation).lower() for word in words]

        # word frequency
        word_counts = Counter(words_cleaned)
        most_common_words = word_counts.most_common(10)  # top 10 words

        # display results
        print("\n=== Word Count Analysis ===")
        print(f"Total Lines      : {num_lines}")
        print(f"Total Words      : {num_words}")
        print(f"Total Characters : {num_chars}\n")

        print("Top 10 Most Frequent Words:")
        print(f"{'Word':<15} {'Count'}")
      
        for word, count in most_common_words:
            print(f"{word:<15} {count}")

    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# main program
if __name__ == "__main__":
    file_path = input("Enter the path to your text file: ")
    analyze_file(file_path)
