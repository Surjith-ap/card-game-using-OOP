class Suit:
    SYMBOL = {"clubs":"♣", "diamonds":"♦", "hearts":"♥", "spades":"♠"}

    def __init__(self, description):
        self._description = description
        self._symbol = Suit.SYMBOL[description.lower()]

    @property
    def description(self):
        return self._description
    
    @property
    def symbol(self):
        return self._symbol