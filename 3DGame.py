import pygame
import time
from os import system
import json
import math

pygame.init()
pygame.Surface.unlock

ball = pygame.image.load("José.jpg")
wall = pygame.image.load("wall.png")
WallTiles = []
ballrect = ball.get_rect()
clock = pygame.time.Clock()

global x
global y
tile = "  "
BBall = False
BxPos = 0
rays = 240
Place = "  "
x = 5
y = 5
BackgroundColor = (210, 210, 160)
PlayerDir = math.pi / 2
global Map

with open("mapa.json", "r") as f:
    Map = json.load(f)
    
global PlayerPos
PlayerPos = [2, 2]

#Creating a list with all the tiles we need
for WallX in range(rays):
    rect = pygame.Rect(wall.get_width() / rays * WallX, 0, wall.get_width() / (rays-10), wall.get_height())
    WallX = wall.subsurface(rect).copy()
    WallTiles.append(WallX)


def LocatePlayer():
    
     for y in range(len(Map)):
        for x in range(len(Map[0])):
            
            if Map[y][x] == "PP":
                PlayerPos[0] = x
                PlayerPos[1] = y

    

screen = pygame.display.set_mode((960, 640))
pygame.display.set_caption("3D Pygame Game")

def pos(x):
    if x <= 0:
        return 0
    else:
        return x


def PlacePlayer(x, y, Tile):
    
    Map[PlayerPos[1]][PlayerPos[0]] = Tile
    Tile =  Map[y][x]
    Map[y][x] = "PP"
    PlayerPos[0] = x
    PlayerPos[1] = y
    return Tile


def ShowMap():
    system('cls')
    for y in range(len(Map)):
        print()
        for x in range(len(Map[0])):
            print(Map[y][x], end="")


LocatePlayer()

jugando = True



def linea(xPos, distance, height):
    
    #pygame.draw.rect(screen, ( int(pos(252 - distance *5)),  int(pos(226 - distance *5)),  int(pos(80 - distance *5))), ((960 / rays) * xPos, screen.get_rect().center[1] - (height / 2), (960 / rays), height))
    screen.blit(pygame.transform.scale(WallTiles[xPos], (WallTiles[xPos].get_width(), height)), ((960 / rays) * xPos, screen.get_rect().center[1] - (height / 2)))
    #Need to fix X deformation


time.sleep(0.5)

lletra = pygame.font.SysFont("Arial", 70, bold = False, italic = False)
imageText = lletra.render("Loading Map...",True, (255,255,255),)
rectangleText = imageText.get_rect()
rectangleText.centerx = screen.get_rect().centerx
rectangleText.centery = screen.get_rect().centery - 50
screen.blit(imageText, rectangleText)
pygame.display.flip()


ShowMap()
#bucle de control del joc per capturar events
while jugando:
    screen.fill(BackgroundColor)
    pygame.draw.rect(screen, (120, 110, 53), (0, screen.get_rect().center[1], 1000, 500))
    
    
    x = PlayerPos[0]
    y = PlayerPos[1]
    josecount = 0
    distance = 1
    height = 100
    
    for i in range(0, rays):
        rDir = 0
        distance = 0.1
        x = 1
        y = 1
        
        rDir = PlayerDir - math.radians(45) + math.radians(i*(90/rays))
        
        if rDir < 0:
            rDir += math.pi * 2
        elif rDir > math.pi * 2:
            rDir -= math.pi * 2

        distance = 0.1

        while True:
            x = round(distance * math.cos(rDir))
            y = round(distance * math.sin(rDir))

            if Map[PlayerPos[1] + y][PlayerPos[0] + x] == " H":
                break

            distance += 0.1
        

            
            if  Map[PlayerPos[1] + y][PlayerPos[0] + x] == "SS":
                
                if josecount == 0:
                    BxPos = i
                    ball = pygame.transform.scale(pygame.image.load("José.jpg"), (1200 / distance, 1200 / distance))
                    josecount += 1
                    BBall = True
                            

            
        
        distance2 = distance * math.cos(rDir - PlayerDir)
        height = 640 / (distance2 / 3)
        linea(i, distance2, height)
    if BBall == True:
        screen.blit(ball, (BxPos * (960 / rays), screen.get_rect().centery))
        BBall = False
        
        



    
    keys = pygame.key.get_pressed()
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jugando = False
    if keys[pygame.K_q]:
        jugando = False
    
    
    if keys[pygame.K_UP] and Map[PlayerPos[1] + round(1 * math.sin(PlayerDir))][PlayerPos[0] + round(1 * math.cos(PlayerDir))] != " H":
        tile = PlacePlayer(PlayerPos[0] + round(1 * math.cos(PlayerDir)), PlayerPos[1] + round(1 * math.sin(PlayerDir)), tile)
    
    if keys[pygame.K_DOWN] and Map[PlayerPos[1] - round(1 * math.sin(PlayerDir))][PlayerPos[0] - round(1 * math.cos(PlayerDir))] != " H":
        tile = PlacePlayer(PlayerPos[0] - round(1 * math.cos(PlayerDir)), PlayerPos[1] - round(1 * math.sin(PlayerDir)), tile)
    
    
    if keys[pygame.K_LEFT]:
        PlayerDir -= 0.15

    
    if keys[pygame.K_RIGHT]:
        PlayerDir += 0.15
        
    if keys[pygame.K_j]:
        tile = "SS"
        
    if PlayerDir > (math.pi * 2):
        PlayerDir = 0
    elif PlayerDir < 0:
        PlayerDir = (math.pi * 2)
        
    
    


    
    pygame.display.flip()

    clock.tick(15)
    


    
pygame.quit()

