from src.models.repositories.musics_repository import musics_repository

class PlaylistCreatorController:

    def create_playlist(self) -> dict:
        try:
            new_playlist = self.__create_playlist(self.__get_all_musics_and_verify())
            return self.__format_response(new_playlist)
        except Exception as e:
            return self.__format_error_response(e)
    
    def __get_all_musics_and_verify(self) -> list:
        all_musics = musics_repository.get_all_musics()
        if not all_musics:
            raise ValueError("No musics found in the repository.")
        return all_musics
    
    def __create_playlist(self, musics: list) -> dict:
        if not musics:
            raise ValueError("Music list cannot be empty.")
        
        new_playlist = random.shuffle(musics)
        return new_playlist
        
    def __format_response(self, playlist: list) -> dict:
        return {"success": True, "playlist": playlist}
    
    def __format_error_response(self, error: Exception) -> dict:
        return {"success": False, "error": str(error)}
    

    
