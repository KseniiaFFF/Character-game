import random

from abc import ABC, abstractmethod

points = 0
coins = random.randint(10,30)
mana = random.randint(100,1000)

class Store():

    def move(self, hero):

        goods = {
            'helmet' : ('strenght', 1), 
            'armour' : ('strenght', 1), 
            'trousers' : ('agility', 1), 
            'boots' : ('agility', 1), 
            'potion' : ('magic', 1), 
            'frog' : ('magic', 1)
        }
        prices = {}
        name = []
        cart = []

        for item in goods:
            prices[item] = random.randint(5,25)
            print (item, '=', prices[item])
        print(f'Your coins {coins}')

        while True:
            user_enter = input('Enter product(0-exit): ')

            if user_enter == '0':
                for item in name:
                    skill, value = goods[item]
                    hero.skills_copy[skill] += value
                print(f'Exit. Your purchases: {name}')
                print(f' = Hero skills = : {hero.skills_copy} ')
                break

            if user_enter in goods:
                cart.append(prices[user_enter])
                name.append(user_enter)
                print('Your cart: ', name, 'Total: ', sum(cart))
            else:    
                print('Error')


class Item():

    def __init__(self):
        self.improvement = {
            'magic' : ('magic', 1), 
            'agility' : ('agility', 1), 
            'strenght' : ('strenght', 1),
        }


    def move(self, hero):
        
        action = ['0','1']
        prices = {}
        name = []
        cart = []

        for item in self.improvement:
            prices[item] = random.randint(150,250)
            print (item, '=', prices[item])

        while True:
            user_enter = input('What do you want to improve? Use random improvement (half the price, one time only) - enter 1. Exit - 0. : ')

            if user_enter not in action and user_enter not in self.improvement:
                print('Error')

            if user_enter == '0':
                print(f'Exit. Your improvement: {name}')
                key = ", ".join(name)
                for key in name:
                    hero.skills_copy[key] += 1
                print('Your skills: ', hero.skills_copy)
                break

            if user_enter == '1':
                key = random.choice(list(self.improvement.keys()))
                name.append(key)
                cart.append(prices[key]/2)
                print('Your cart: ', name, 'Total: ', sum(cart))
                hero.skills_copy[key] += 1
                print(f' = Hero skills = : {hero.skills_copy} ')
                break

            if user_enter in self.improvement:
                cart.append(prices[user_enter])
                name.append(user_enter)
                print('Your cart: ', name, 'Total: ', sum(cart))
        


class Magic(Item):

    def move(self, hero):

        if random.random() < 0.05:
            hero.skills_copy['magic'] += 5
            print(hero.skills_copy)
        elif random.random() < 0.15:
            hero.skills_copy['magic'] += 4
            print(hero.skills_copy, '15')
        elif random.random() < 0.25:
            hero.skills_copy['magic'] += 3
            print(hero.skills_copy, '25')    
        elif random.random() < 0.35:
            hero.skills_copy['magic'] += 2
            print(hero.skills_copy, '35')
        else:
            hero.skills_copy['magic'] += 1
            print(hero.skills_copy, '1')    



class Hero(ABC):

    def __init__(self):

        self.which_gender = random.choice(['~woman~','~man~'])
        self.which_image = ['🥷', '💪', '🧙', '🦸‍♂️']
        self.skills_copy = {
            'magic' : 0,
            'agility' : 0,
            'strenght' : 0
        }
        self.clothes = ['magic staff', 'nunchucks', 'silent boots', 'armour', 'magic wand', 'dummy', 'cloak', 'sword', 'hammer', 'swimsuit', 'suitcase', 'fast boots', 'kimono', 'horse', 'BMW']

    @abstractmethod
    def image(self):
        pass

    def gender(self):
        pass

    def skin(self):
        pass


class Thief(Hero):

    def __init__(self):

        super().__init__()
        self.skills_copy['magic'] = 1
        self.skills_copy['agility'] = 5
        self.skills_copy['strenght'] = 1
        
    def image(self):
        skin_thief = ", ".join(self.which_image)
        print(f' === THIEF === {skin_thief[0]}')
        print(f' = Thiefs skills = : {self.skills_copy} ')
        print()

    def gender(self):
        print(self.which_gender)

    def skin(self):
        print('The thief has: ', random.choice(self.clothes))
        print()


class Warrior(Hero):

    def __init__(self):

        super().__init__()
        self.skills_copy['magic'] = 1
        self.skills_copy['agility'] = 1
        self.skills_copy['strenght'] = 5

    def image(self):
        skin_warrior = ", ".join(self.which_image)
        print(f' === WARRIOR === {skin_warrior[3]}')
        print(f' = Warriors skills = : {self.skills_copy} ')

    def gender(self):
        print(self.which_gender)

    def skin(self):
        print('The warrior has: ', random.choice(self.clothes))
        print()


class Wizard(Hero):

    def __init__(self):

        super().__init__()
        self.skills_copy['magic'] = 5
        self.skills_copy['agility'] = 1
        self.skills_copy['strenght'] = 1

    def image(self):
        skin_wizard = ", ".join(self.which_image)
        print(f' === WIZARD === {skin_wizard[6]}')
        print(f' = Wizards skills = : {self.skills_copy} ')

    def gender(self):
        print(self.which_gender)

    def skin(self):
        print('The wizard has: ', random.choice(self.clothes))
        print()


class Universal(Hero):

    def __init__(self):

        super().__init__()
        self.skills_copy['magic'] = random.randint(1,3)
        self.skills_copy['agility'] = random.randint(1,3)
        self.skills_copy['strenght'] = random.randint(1,3)

    def image(self):
        if self.skills_copy['magic'] > self.skills_copy['agility'] and self.skills_copy['magic'] > self.skills_copy['strenght']:
            skin_wizard = ", ".join(self.which_image)
            print(f' === WIZARD === {skin_wizard[6]}')
        elif self.skills_copy['agility'] > self.skills_copy['magic'] and self.skills_copy['agility'] > self.skills_copy['strenght']:
            skin_thief = ", ".join(self.which_image)
            print(f' === THIEF === {skin_thief[0]}')   
        elif self.skills_copy['strenght'] > self.skills_copy['magic'] and self.skills_copy['strenght'] > self.skills_copy['agility']:
            skin_warrior = ", ".join(self.which_image)
            print(f' === WARRIOR === {skin_warrior[3]}')     
        else:
            skin_wizard = ", ".join(self.which_image)
            print(f' === HERO === {skin_wizard[9]}')
        
    def gender(self):
        print(self.which_gender)
        print(f' = Universal hero skills = : {self.skills_copy} ')

    def skin(self):
        print('The hero has: ', random.choice(self.clothes))


class Enemy(Hero):

    def __init__(self):

        super().__init__()
        self.skills_copy['magic'] = random.randint(1,3)
        self.skills_copy['agility'] = random.randint(1,3)
        self.skills_copy['strenght'] = random.randint(1,3)

    def image(self):
        if self.skills_copy['magic'] > self.skills_copy['agility'] and self.skills_copy['magic'] > self.skills_copy['strenght']:
            skin_wizard = ", ".join(self.which_image)
            print(f'Your enemy === WIZARD === {skin_wizard[6]}')
        elif self.skills_copy['agility'] > self.skills_copy['magic'] and self.skills_copy['agility'] > self.skills_copy['strenght']:
            skin_thief = ", ".join(self.which_image)
            print(f'Your enemy === THIEF === {skin_thief[0]}')   
        elif self.skills_copy['strenght'] > self.skills_copy['magic'] and self.skills_copy['strenght'] > self.skills_copy['agility']:
            skin_warrior = ", ".join(self.which_image)
            print(f'Your enemy === WARRIOR === {skin_warrior[3]}')     
        else:
            skin_wizard = ", ".join(self.which_image)
            print(f'Your enemy === HERO === {skin_wizard[9]}')
        
    def gender(self):
        print(self.which_gender)
        print(f' = Universal hero skills = : {self.skills_copy} ')

    def skin(self):
        print('The hero has: ', random.choice(self.clothes))

def choose_hero():
    print('=== Hello, enter the hero ===')
    print('= 1 - Thief =')
    print('= 2 - Warrior =')
    print('= 3 - Wizard =')
    print('= 4 - Universal hero =')

    while True:
        choice = int(input('Enter a number: '))

        if choice == 1 : return Thief()
        elif choice == 2 : return Warrior()
        elif choice == 3 : return Wizard()
        elif choice == 4 : return Universal()

        print('Error number')

def main_menu():

    hero = choose_hero()
    hero.image()

    store = Store()
    use_points = Item()
    use_magic = Magic()
    fight_enemy = Enemy()

    while True:
        print('=== MENU ===')  
        print('= 1 - view your skills =')      
        print('= 2 - visit the store =')  
        print('= 3 - use magic =') 
        print('= 4 - up your skills with points =') 
        print('= 5 - to meet with random enemy =') 
        print('= 0 - EXIT =') 

        choice = int(input('Enter number: '))

        if choice == 1:
            print(f'Your skills now {hero.skills_copy}')
        elif choice == 2:
            store.move(hero)  
        elif choice == 3:
            use_magic.move(hero)  
        elif choice == 4:
            use_points.move(hero)
        elif choice == 5:
            fight_enemy.image()    
        elif choice == 0:
            print('Game over')
            exit()    
        else:
            print('Error command')    

main_menu()
        