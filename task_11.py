class Dessert:
    def __init__(self, name=None, calories=None):
        self.name = name
        self.calories = calories

    def is_healthy(self):
        if isinstance(self.calories, (int, float)) and self.calories < 200:
            return True
        return False

    def is_delicious(self):
        return True