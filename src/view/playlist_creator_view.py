import os

class PlaylistCreatorView:
    
    def playlist_creator_success(self, controller_response) -> None:
        self.__clear()
        print("Playlist creation was successful! \n\n")

        for music in controller_response["playlist"]:
            message = '''
                Titulo da musica: {}
                Artista: {}
                Ano: {}
                
            '''.format(music.title, music.artist, music.year)
    
            print(message)

    def playlist_creator_error(self, controller_response):
        self.__clear()
        print(f"Error to create playlist: {controller_response["error"]}")

    def __clear(self):
        os.system("cls||clear")