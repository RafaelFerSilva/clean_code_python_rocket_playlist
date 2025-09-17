from src.models.entities.music import Music


class __MusicsRepository:
    def __init__(self):
        self.__music_list = []
    
    def add_music(self, music: Music) -> None:
        if isinstance(music, Music):
            self.__music_list.append(music)
        else:
            raise TypeError("Expected an instance of Music")
        self.__music_list.append(music)
    
    def remove_music(self, music: Music) -> Music:
        if music in self.__music_list:
            self.__music_list.remove(music)
        else:
            raise ValueError("Music not found in the list")
    
    def find_music_by_title(self, title: str) -> Music:
        for music in self.__music_list:
            if music.title == title:
                return music
        raise ValueError("Music with the given title not found")
    
    def get_all_musics(self) -> list[Music]:
        return self.__music_list

musics_repository = __MusicsRepository()
