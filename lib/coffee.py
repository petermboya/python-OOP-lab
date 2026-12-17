class Coffee:
    """Represents a coffee sold by the bookstore."""

    def __init__(self, size, price):
        # Set the size and price when a Coffee is created
        self.size = size
        self.price = price

    @property
    def size(self):
        # Return the stored size
        return self._size

    @size.setter
    def size(self, value):
        # Only accept Small, Medium or Large
        if value in ("Small", "Medium", "Large"):
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        # Leave a tip, which raises the price by 1
        print("This coffee is great, here's a tip!")
        self.price += 1