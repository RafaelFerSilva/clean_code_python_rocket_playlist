class Music:
    def __init__(self, title: str, artist: str, year: int):
        self.title = title
        self.artist = artist
        self.year = year

    def __str__(self):
        return f"{self.title} by {self.artist}, released in {self.year}"

    def to_dict(self) -> dict:
        return {"title": self.title, "artist": self.artist, "year": self.year}
    
    