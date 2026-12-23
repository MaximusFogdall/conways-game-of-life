import os
import time
from datetime import datetime
import pygame, sys
import math
import json

pygame.init()
screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()

pygame.display.set_caption("Conway's Game of Life")

cells = [{'x': 36, 'y': 35}, {'x': 36, 'y': 34}, {'x': 37, 'y': 33}, {'x': 37, 'y': 34}, {'x': 35, 'y': 33}]
cameraPos = (-80, -80)
# Numbers are offset because I resized the game window.

if os.path.exists("data.json"):
    with open("data.json", "r") as read_file:
        savedJson = json.load(read_file)
        cells = (savedJson["cells"])
        cameraPos = (savedJson["cameraPos"][0], savedJson["cameraPos"][1])

intialCellList = cells

cameraSpeed = 5

cellsForReproduction = 3

simulation = False

mouse = [pygame.mouse.get_pressed(), pygame.mouse.get_pressed()]


def getNeighbors(cell):
    neighbors = []
    for c in cells:
        if math.floor(math.sqrt(math.pow((c["x"] - cell["x"]), 2) + math.pow((c["y"] - cell["y"]), 2))) == 1:
            neighbors.append(c)
    return len(neighbors)


def getSurroundingSpaces(cell):
    return [
        {
            "x": cell["x"] + 1,
            "y": cell["y"]
        },
        {
            "x": cell["x"] - 1,
            "y": cell["y"]
        },
        {
            "x": cell["x"],
            "y": cell["y"] + 1
        },
        {
            "x": cell["x"],
            "y": cell["y"] - 1
        },
        {
            "x": cell["x"] + 1,
            "y": cell["y"] + 1
        },
        {
            "x": cell["x"] - 1,
            "y": cell["y"] - 1
        },
        {
            "x": cell["x"] - 1,
            "y": cell["y"] + 1
        },
        {
            "x": cell["x"] + 1,
            "y": cell["y"] - 1
        }
    ]


def inCellList(cell, list):
    cellDoesExist = False
    for c in list:
        if c["x"] == cell["x"] and c["y"] == cell["y"]:
            cellDoesExist = True

    return cellDoesExist

def nextGen(neighborsNeeded):
    newCellList = []

    spacesToCheck = []

    for c in cells:
        # survival of current cells
        neighbors = getNeighbors(c)
        if (neighbors == neighborsNeeded or neighbors == neighborsNeeded - 1) and not inCellList(c, newCellList):
            newCellList.append(c)

        # birth of new cells
        for space in getSurroundingSpaces(c):
            alreadyChecked = False
            for s in spacesToCheck:
                if s["x"] == space["x"] and s["y"] == space["y"]:
                    alreadyChecked = True
            if not alreadyChecked:
                spacesToCheck.append(space)

    for s in spacesToCheck:
        if getNeighbors(s) == neighborsNeeded and not inCellList(s, newCellList):
            newCellList.append(s)


    return newCellList


timeOfLastGen = time.time()
gameTime = time.time()
timeInBetweenGens = 0

lastSave = str(datetime.now().time())

while True:
    clock.tick(60)
    screen.fill("#0a0a0a")
    gameTime = time.time()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        mouse[0] = mouse[1]
        mouse[1] = pygame.mouse.get_pressed()

        draggingEvent = mouse[1][0] and mouse[0][0]

        if not simulation and mouse[1][0]:
            x_target = int(round(pygame.mouse.get_pos()[0] - cameraPos[0]) / 10)
            y_target = int(round(pygame.mouse.get_pos()[1] - cameraPos[1]) / 10)

            cellExists = False

            for c in cells:
                if c["x"] == x_target and c["y"] == y_target:
                    cellExists = True
                    cellNumber = cells.index(c)

            if not draggingEvent:
                if not cellExists:
                    cells.append({
                        "x": x_target,
                        "y": y_target
                    })

                    draggingEventType = "adding"

                elif cellExists:
                    cells.remove(cells[cellNumber])
                    draggingEventType = "removing"
            else:
                if draggingEventType == "adding":
                    if not cellExists:
                        cells.append({
                            "x": x_target,
                            "y": y_target
                        })

                if draggingEventType == "removing":
                    for c in cells:
                        if c["x"] == x_target and c["y"] == y_target:
                            cells.remove(cells[cellNumber])

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if simulation:
                    pygame.display.set_caption("Conway's Game of Life (Paused) - Last saved at " + lastSave)
                    simulation = False
                else:
                    pygame.display.set_caption("Conway's Game of Life - Last saved at " + lastSave)
                    simulation = True

            if event.key == pygame.K_r:
                simulation = False
                pygame.display.set_caption("Conway's Game of Life (Paused) - Last saved at " + lastSave)
                cells = intialCellList

            if event.key == pygame.K_e and not simulation:
                intialCellList = cells
                lastSave = str(datetime.now().time())
                pygame.display.set_caption("Conway's Game of Life (Paused) - Last saved at " + lastSave)
                with open("data.json", "w") as write_file:
                    json.dump({
                        'cells': intialCellList,
                        'cameraPos': [cameraPos[0], cameraPos[1]]
                    }, write_file)

            if event.key == pygame.K_t and not simulation:
                cells = nextGen(cellsForReproduction)

            if event.key == pygame.K_0:
                timeInBetweenGens = 0
            if event.key == pygame.K_1:
                timeInBetweenGens = 0
            if event.key == pygame.K_2:
                timeInBetweenGens = 0.25
            if event.key == pygame.K_3:
                timeInBetweenGens = 0.5
            if event.key == pygame.K_4:
                timeInBetweenGens = 0.75
            if event.key == pygame.K_5:
                timeInBetweenGens = 1
            if event.key == pygame.K_6:
                timeInBetweenGens = 1.25
            if event.key == pygame.K_7:
                timeInBetweenGens = 1.5
            if event.key == pygame.K_8:
                timeInBetweenGens = 1.75
            if event.key == pygame.K_9:
                timeInBetweenGens = 2

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        cameraPos = (cameraPos[0] + cameraSpeed, cameraPos[1])
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        cameraPos = (cameraPos[0] - cameraSpeed, cameraPos[1])
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        cameraPos = (cameraPos[0], cameraPos[1] + cameraSpeed)
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        cameraPos = (cameraPos[0], cameraPos[1] - cameraSpeed)


    for c in cells:
        pygame.draw.rect(screen, (30, 199, 196), ((c["x"] * 10) + cameraPos[0], (c["y"] * 10) + cameraPos[1], 10, 10))

    pygame.display.update()


    if simulation and gameTime - timeOfLastGen > (0.1 + timeInBetweenGens):
        timeOfLastGen = time.time()
        cells = nextGen(cellsForReproduction)