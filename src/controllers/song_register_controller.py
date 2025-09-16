
class SongRegisterController:
    def __init__(self):
        self.songs = []

    def insert(self, new_song_informations: dict) -> dict:
        try:
            self.__verify_songs_infos(new_song_informations)
            self.__verify_if_song_already_registered(new_song_informations)
            self.__insert_song(new_song_informations)
            return self.__format_response(new_song_informations)
        except Exception as e:
            return self.__format_error_response(e)

    def __verify_songs_infos(self, new_song_informations: dict) -> None:
        if len(new_song_informations["title"]) > 100:
            raise Exception("The title of the song exceeds the maximum length of 100 characters.")
        
        year = int(new_song_informations.get("year", 0))
        if year >= 2026:
            raise Exception("The year of the song cannot be in the future.")
    
    def __verify_if_song_already_registered(self, new_song_informations: dict) -> None:
        pass

    def __insert_song(self, new_song_informations: dict) -> None:
        pass

    def __format_response(self, new_song_informations: dict) -> dict:
        return {
            "success": True,
            "count": 1,
            "attributes": {
                "title": new_song_informations["title"]
            }
        }


    def __format_error_response(self, err: Exception) -> dict:
        return {
            "success": False,
            "error": str(err)
        }