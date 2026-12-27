"""Print the short list that the image keeps."""
with open("stock.txt") as stock:
    print(stock.read(), end="")
