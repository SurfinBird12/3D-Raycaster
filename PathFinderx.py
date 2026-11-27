import json
import time
from os import system


global Map

JosePos = [0,0]
PlayerPos = [0,0]
global Explored
Explored = []


class explored():
    
    def FetchSons(self):
        self.sons = []
        
        for x in range(-1, 1):
            for y in range(-1, 1):
                print(Explored)
                if self.xEpos + x == self.xEpos and self.yEpos + y == self.yEpos:
                    pass

#                 elif not((self.xEpos + x, self.yEpos + y) in Explored):
                else:
                    self.sons.append(explored(self.xEpos + x,self.yEpos + y, (self.xEpos, self.yEpos), False))
                    Explored.append((self.xEpos + x,self.yEpos + y))
                    print("Añadio")

        
        self.AnalizeSons()
                    
    def AnalizeSons(self):
        self.sonsvalues = []
        
        for son in self.sons:
            self.sonsvalues.append(son.odistance + son.fdistance)
            
        for son in self.sons:
            if son.odistance + son.fdistance == min(self.sonsvalues):

                if Map[son.yEpos][son.xEpos] != " H":
                    son = explored(self.xEpos + son.xEpos, self.yEpos + son.yEpos, (self.xEpos, self.yEpos), True)
                break

                
        del self
                
        
    def __init__(self, xEpos, yEpos, parent, choose):
        

        self.xEpos = xEpos
        self.yEpos = yEpos
        self.parent = parent
        self.choose = choose
        self.sons = []
        self.odistance = [JosePos[0] - xEpos, JosePos[1] - yEpos]
        self.fdistance = [PlayerPos[0] - xEpos, PlayerPos[1] - yEpos]
        
        if choose == True:
            if Map[yEpos][xEpos] == "PP":
                print("Encontrao!")
                
            elif Map[yEpos][xEpos] == " H":
                del self
        
            elif (Map[yEpos][xEpos] == "  " or Map[yEpos][xEpos] == "SS"):
                self.FetchSons()
        
    
        
    
                    
    


with open("mapa.json", "r") as f:
    Map = json.load(f)
    
def LocatePlayer():
    
     for y in range(len(Map)):
        for x in range(len(Map[0])):
            
            if Map[y][x] == "PP":
                PlayerPos[0] = x
                PlayerPos[1] = y
                
def LocateJose():
    
     for y in range(len(Map)):
        for x in range(len(Map[0])):
            
            if Map[y][x] == "SS":
                JosePos[0] = x
                JosePos[1] = y

def ShowMap():
    system('cls')
    for y in range(len(Map)):
        print()
        for x in range(len(Map[0])):
            print(Map[y][x], end="")


LocatePlayer()
LocateJose()
print(JosePos)

inici = explored(JosePos[0], JosePos[1], "NaN", True)

ShowMap()
while True:
    
    
    
    time.sleep(1)