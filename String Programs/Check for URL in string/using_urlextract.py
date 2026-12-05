from urlextract import URLExtract
extractor = URLExtract()
s = input("Enter a string: ")
urls = extractor.find_urls(s)
print("URLs:", urls)