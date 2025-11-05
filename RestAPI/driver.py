class Driver:
    def __init__(self, name: str, age: int, team: str, wins: int, world_champion: int):
        self.name = name
        self.age = age
        self.team = team
        self.wins = wins
        self.world_champion = world_champion

    def to_dict(self):
        return{
            "name": self.name,
            "age": self.age,
            "team": self.team,
            "wins": self.wins,
            "world champion" : self.world_champion
        }
    @staticmethod
    def dict_to_class(data):
        return Driver(data["name"],data["age"],data["team"],data["wins"],data["world champion"])