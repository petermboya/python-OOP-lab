class Book:
    """Represents a book that can be read online."""

    def __init__(self, title, page_count):
        # Set the title and page count when a Book is created
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        # Return the stored page count
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        # Only accept whole numbers for the page count
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        # Simulate turning to the next page
        print("Flipping the page...wow, you read fast!")