import pygame
import time
from os import system
import json
import math

def game(BackgroundColor, Map, LightIntensity, WallColor, FloorColor, Monster):

    pygame.init()
    pygame.Surface.unlock

    ball = pygame.image.load(Monster)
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
    #BackgroundColor = (210, 210, 160)
    PlayerDir = math.pi / 2


    with open(Map, "r") as f:
        Map = json.load(f)
        
    global PlayerPos
    PlayerPos = [2, 2]



    def LocatePlayer():
        
        for y in range(len(Map)):
            for x in range(len(Map[0])):
                
                if Map[y][x] == "PP":
                    PlayerPos[0] = x
                    PlayerPos[1] = y

        

    screen = pygame.display.set_mode((960, 640))
    pygame.display.set_caption("3D Pygame Game")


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



        pygame.draw.rect(screen, ( int(max(0, WallColor[0] - distance * LightIntensity)),  int(max(0, WallColor[1] - distance * LightIntensity)),  int(max(0, WallColor[2] - distance * LightIntensity))), ((960 / rays) * xPos, screen.get_rect().center[1] - (height / 2), (960 / rays), height))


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
        
        
        x = PlayerPos[0]
        y = PlayerPos[1]
        josecount = 0
        distance = 1
        height = 100

        for i in range(1, 320):
            pygame.draw.rect(screen, (int(min(255, max(0, FloorColor[0] - (80 - i / (LightIntensity*4) * LightIntensity)))),  int(min(255, max(0, FloorColor[1] - (80 - i / (LightIntensity*4) * LightIntensity)))), int(min(255, max(0, FloorColor[2] - (80 - i / (LightIntensity*4) * LightIntensity))))), (0, screen.get_rect().center[1] + i, 990, 1))
            pygame.draw.rect(screen, (int(min(255, max(0, BackgroundColor[0] - i / (LightIntensity*2) * LightIntensity))),  int(min(255, max(0, BackgroundColor[1] - i / (LightIntensity*2) * LightIntensity))), int(min(255, max(0, BackgroundColor[2] - i / (LightIntensity*2) * LightIntensity)))), (0, i, 990, 1))
        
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
                        ball = pygame.transform.scale(pygame.image.load(Monster), (1700 / distance, 1700 / distance))
                        josecount += 1
                        BBall = True
                                

                
            
            distance2 = distance * math.cos(rDir - PlayerDir)
            height = 1400 / (distance2)
            linea(i, distance2, height)
        if BBall == True:
            screen.blit(ball, (BxPos * (960 / rays), screen.get_rect().centery-50))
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

game([122, 120, 109], "mapa.json", 15, [64, 99, 70], [51, 39, 32], "/home/SurfinBird/Documentos/Programming/Python/3D-Raycaster-main/Monster/ThePenisMonkey.png")
#game(BackgroundColor, Map, LightIntensity, WallColor, FloorColor, Monster)