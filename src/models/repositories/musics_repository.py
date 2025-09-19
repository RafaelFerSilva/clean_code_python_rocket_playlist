from src.models.entities.music import Music


class __MusicsRepository:
    def __init__(self):
        self.__music_list = []
    
    def add_music(self, music: Music) -> None:
        self.__music_list.append(music)
    
    def find_music_by_title(self, title: str) -> Music:
        for music in self.__music_list:
            if music.title == title:
                return music
        
        return None
        
    def get_all_musics(self) -> list[Music]:
        print(f"Total musics: {len(self.__music_list)}")
        return self.__music_list

musics_repository = __MusicsRepository()
