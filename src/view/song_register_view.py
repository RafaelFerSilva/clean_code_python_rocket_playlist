import os

class SongRegisterView:
    # def __init__(self):
    #     self.songs = []
    
    def registry_song_initial(self) -> dict:
        self.__clear()
        print("Implementar Nova Musica \n\n")

        title = input("Determine o nome da musica: ")
        artist = input("Determine o nome do artista: ")
        year = input("Determine o ano da musica: ")

        new_song_informations = {"title": title, "artist": artist, "year": year}

        return new_song_informations
    
    def __clear(self):
        os.system("cls||clear")

    # def add_song(self, song_name):
    #     self.songs.append(song_name)
    #     return f"Song '{song_name}' added successfully."

    # def list_songs(self):
    #     return self.songs if self.songs else "No songs registered yet."

    # def remove_song(self, song_name):
    #     if song_name in self.songs:
    #         self.songs.remove(song_name)
    #         return f"Song '{song_name}' removed successfully."
    #     return f"Song '{song_name}' not found." 