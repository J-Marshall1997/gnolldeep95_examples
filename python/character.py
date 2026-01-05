from api_client import ApiClient

class CharactersAPI:
    def __init__(self, client: ApiClient):
        self.client = client

    def _list(self):
        response = self.client._get(
            "api/characters",
            headers={"Authorization": f"ApiKey {self.client.api_key}"},
        )
        assert response.status_code == 200, f"Get characters failed: {response.status_code} {response.text}"

        characters = response.json()
        assert isinstance(characters, list)
        return characters if characters else None
    
    def _get(self, id):
        response = self.client._get(
            "api/characters/detail",
            headers={"Authorization": f"ApiKey {self.client.api_key}"},
            params={"id": id},
        )
        assert response.status_code == 200, f"Get character info failed: {response.status_code} {response.text}"

        character_info = response.json()
        assert isinstance(character_info, dict)
        return character_info if character_info else None

    def _move(self, id: str, direction: str):

        direction = self.expand_shortened_direction(direction)
        assert direction in {"north", "south", "east", "west", "up", "down"}

        # Verify that character can move in the direction specified
        character_info = self._get(id=id)
        assert character_info[f"exit_{direction[0]}"], f"Can not move {direction}"

        # Move the character
        payload = {
            "character_id": id,
            "direction": direction,
        }
        response = self.client._post(
            "api/move",
            headers={
                "Authorization": f"ApiKey {self.client.api_key}",
                "Content-Type": "application/json",    
            },
            data=payload,
        )
        assert response.status_code == 200, f"Failed to move character {id}, direction {direction}: {response.status_code} {response.text}"

        new_location = response.json()
        assert isinstance(new_location, dict)
        print(f"Moved character. Now at {new_location['x']},{new_location['y']} on level {new_location['level']}")
        return new_location

    def _path(self, id: str, path: list):
        for direction in path:
            direction = self.expand_shortened_direction(direction)
            self._move(id=id, direction=direction)

    def expand_shortened_direction(direction):
        if direction == "u":
            direction = "up"
        if direction == "d":
            direction = "down"
        if direction == "e":
            direction = "east"
        if direction == "n":
            direction = "north"
        if direction == "s":
            direction = "south"
        if direction == "w":
            direction = "west"
        return direction