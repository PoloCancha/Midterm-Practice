# Write a function that takes the name of a text file as a parameter, print out the 3 letter words that start with "b"
import requests

def download_book(url):
    """
    Download a book from a url
    :param url: the url to download
    :return: None
    """
    response = requests.get(url)
    print(response.status_code)
    with open('book.html', 'w') as file:
        file.write(response.text)

# download_book('https://www.gutenberg.org/cache/epub/43/pg43.txt')

def find_words(book_filename):
    """
    Find 3 letter words starting with b inside the book
    :param book_filename: the name of the file containing the book
    :return: None
    """
    found_words = []
    special_characters = ".,;?!”"
    with open("book.html", "r") as file:
        for line in file:
            line = line.lower()
            #santise the words by removing punctuation
            for c in special_characters:
                line = line.replace(c, "")
            words = line.split()
            for word in words:
                if len(word) == 3 and word[0] == "b" and word not in found_words:
                    found_words.append(word)
    print(len(found_words))
    print(found_words)

find_words("book.html")



def find_words1(book_filename):
    """
    Find 4 letter words starting with f inside the book
    :param book_filename: the name of the file containing the book
    :return: None
    """
    found_words = []
    special_characters = ".,;?!”"
    with open("book.html", "r") as file:
        for line in file:
            line = line.lower()
            #santise the words by removing punctuation
            for c in special_characters:
                line = line.replace(c, "")
            words = line.split()
            for word in words:
                if len(word) == 4 and word[0] == "s" and word not in found_words:
                    found_words.append(word)
    print(len(found_words))
    print(found_words)

find_words1("book.html")