#基底クラス
class HumanClass:
    #イニシャライザ
    def __init__(self):
        print("HumanClassのinit")
        self.hp = 100

    def defend(self):
        print("防御")

#派生クラス
class WizardClass(HumanClass):
                #↑継承
    def __init__(self):
        print("WizardClassのイニシャライザ")
        #Humanclassの方の呼び出し
        super().__init__()
        self.mp = self.hp * 0.5
    
    def cast_spell(self):
        print("呪文を唱える")

    def output_info(self):
        print(f"現在のHPは{self.hp}で、"
              f"MPは{self.mp}です")
        
class SwordFighterClass:
    def __init__(self):
        print("SwordFighterClassのイニシャライザ")

    def attack(self):
        print("剣で攻撃する")

#多重継承
class MagicSwordFiterClass(WizardClass,SwordFighterClass):
    #先に書いたクラスが優先される
    pass

wizard = WizardClass()
wizard.output_info()
new = MagicSwordFiterClass()
new.cast_spell()
new.attack()


#多重継承ができる言語は限られている。PHPなどはできない