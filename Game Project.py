import random

class Player:

    def __init__(self,name):
        self.name = name
        self._lives = 3
        self._level = 1
        self.score = 0

    def _get_lives(self):
        return self._lives

    def _set_lives(self,lives):
        if lives >= 0:
            self._lives = lives
        else :
            print("Lives cannot be less than zero.")
            self._lives = 0

    def _get_level(self):
        return self._level

    def _set_level(self,level):
        if level > 0:
            delta = level - self._level
            self.score = delta*100
            self._level = delta
        else :
            print("Level cannot be less than one.")

    lives = property(_get_lives,_set_lives)
    level = property(_get_level, _set_level)
    def __str__(self):
        return f'Name:{self.name}, Lives:{self.lives}, Score:{self.score},level:{self._level}\n'


class Enemy:
    def __init__(self, name='zombie', hit_points=0, lives=1):
        self.name = name
        self.hit_points = hit_points
        self.lives = True

    def take_damage(self, damage):
        rem_points = self.hit_points - damage
        if rem_points >= 0:
            self.hit_points = rem_points
            print(f'I Took {damage} Damage ,My Remaining Health is {rem_points} HP')
        else:
            self.lives -= 1
            if self.lives > 0:
                print(f'{self.name} lost a life')
            else:
                print('I Am Dead because Of Brutality ')
                self.lives = False

    def __str__(self):
        return f'Enemy Name : {self.name},Enemy lives : {self.lives},Hit points : {self.hit_points}'


class Bone_breaker(Enemy):
    def __init__(self, name):
        super().__init__(name=name, lives=2, hit_points=12)

    def break_bone(self):
        return f'I am {self.name}, I broke your bone'


class Blood_drinker(Enemy):

    def __init__(self, name):
        super().__init__(name=name, lives=3, hit_points=50)

    def dodge(self):
        if random.randint(1, 5) == 5:
            print(f'{self.name} : Dodged, & Saved, mar moj\n')
            return True
        else:
            return False

    def take_damage(self, damage):
        if not self.dodge():
            super().take_damage(damage=damage)


class Final_Vampire(Blood_drinker):
    def __init__(self, name):
        super().__init__(name)
        self.hit_points = 100

    def take_damage(self, damage):
        super().take_damage(damage // 4)


Player = Player('Rana')
# print(Player.name)
# print(Player.lives)
Player.lives -= 1
print(Player)

print(Player)

Player.level = 1
print(Player)
Player.level += 3
print(Player)

Big_teeth = Enemy('Big Teeth',12,1)
print(Big_teeth)
Big_teeth.take_damage(5)
print(Big_teeth)
Big_teeth.take_damage(6)
print(Big_teeth)
Big_teeth.take_damage(2)
print(Big_teeth)

#METHOD OVERLOADING

dirty_snatcher = Bone_breaker('Bone breaker')
print(f'First Enemy : {dirty_snatcher}')
print(dirty_snatcher.break_bone())

Big_Enemy = Blood_drinker('God of Death')
print(Big_Enemy)
while Big_Enemy.lives > 0:
    Big_Enemy.take_damage(3)
    print('\n')

Final_Enemy = Final_Vampire('Bloody Walker')
print(Final_Enemy)

while Final_Enemy.lives > 0:
    Final_Enemy.take_damage(10)
    print(Final_Enemy)
    print('\n')
