#!/usr/bin/python3
# coding: utf-8

import os
import math

import pygame

from inputhandler import InputHandler

"""
    border.py 1.0 - Example of how to do scaling and creating a border

    Copyright (C) 2026 hlubenow.

    This program is free software: you can redistribute it and/or modify
     it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

#######################################

# Configuration:

SCALEFACTOR = 4

RESX = 320
RESY = 200
RESX_PC = 1500
RESY_PC = 1000
WINDOWPOSITION_X = 175
WINDOWPOSITION_Y = 0

FPS = 60

COLORS = {"black"   : (0, 0, 0),
          "blue"    : (0, 0, 197),
          "red"     : (192, 0, 0),
          "white"   : (189, 190, 197)}


# Point (BORDERWIDTH_PC, BORDERHEIGHT_PC) is point (0, 0) of the retro screen:
BORDERWIDTH_PC  = int((RESX_PC - RESX * SCALEFACTOR) / 2.)
BORDERHEIGHT_PC = int((RESY_PC - RESY * SCALEFACTOR) / 2.)

#######################################

# Main:

class Main:

    def __init__(self):
        os.environ['SDL_VIDEO_WINDOW_POS'] = str(WINDOWPOSITION_X) + ", " + str(WINDOWPOSITION_Y)
        pygame.init()
        self.screen = pygame.display.set_mode((RESX_PC, RESY_PC))
        pygame.display.set_caption("Border Example")
        self.ih = InputHandler(False)
        self.initSprites()
        self.clock = pygame.time.Clock()
        self.running = True
        while self.running:
            self.clocktick = self.clock.tick(FPS)
            self.screen.fill(COLORS["white"])
            self.checkInput()
            self.allSprites.update(self.screen)
            pygame.display.flip()
        pygame.quit()

    def checkInput(self):
        self.keyaction = self.ih.getKeyboardAndJoystickAction()
        if self.keyaction["quit"]:
            self.running = False
            return

    def initSprites(self):
        self.border = Border()
        self.somerectangle = SomeRectangle(40, 20, 140, 90)
        self.border.setColor("red")
        self.allSprites = AllSpritesGroup(self.border, self.somerectangle)


#######################################

# Sprites:

class Border(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.dimensions = ((RESX_PC - 2 * BORDERWIDTH_PC, BORDERHEIGHT_PC, BORDERWIDTH_PC, 0),
                           (BORDERWIDTH_PC, RESY_PC, 0, 0),
                           (BORDERWIDTH_PC, RESY_PC, RESX_PC - BORDERWIDTH_PC, 0),
                           (RESX_PC - 2 * BORDERWIDTH_PC, BORDERHEIGHT_PC, BORDERWIDTH_PC, RESY_PC - BORDERHEIGHT_PC))
        self.images = []
        self.rects  = []
        for i in self.dimensions:
            surface = pygame.Surface((i[0], i[1]))
            rect    = surface.get_rect()
            rect.topleft = (i[2], i[3])
            self.images.append(surface)
            self.rects.append(rect)

    def setColor(self, colorname):
        for i in self.images:
            i.fill(COLORS[colorname])

    def update(self, screen):
        for i in range(len(self.images)):
            screen.blit(self.images[i], self.rects[i])


class SomeRectangle(pygame.sprite.Sprite):

    def __init__(self, width, height, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.width  = width
        self.height = height
        self.x      = x
        self.y      = y
        self.createImage()
        self.setPosition(self.x, self.y)

    def setPosition(self, x, y):
        x_pc = x * SCALEFACTOR + BORDERWIDTH_PC
        y_pc = y * SCALEFACTOR + BORDERHEIGHT_PC
        self.rect.topleft = (x_pc, y_pc)

    def createImage(self):
        width_pc   = self.width * SCALEFACTOR
        height_pc  = self.height * SCALEFACTOR
        self.image = pygame.Surface((width_pc, height_pc))
        self.rect  = self.image.get_rect()
        pygame.draw.rect(self.image, COLORS["blue"], self.rect)

    def update(self, screen):
        screen.blit(self.image, self.rect)


#######################################

# Groups:

class AllSpritesGroup(pygame.sprite.Group):

    def __init__(self, *args):
        pygame.sprite.Group.__init__(self, *args)

    def update(self, screen):
        for s in self.sprites():
            s.update(screen)

#######################################

Main()
