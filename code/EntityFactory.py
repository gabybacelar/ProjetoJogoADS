#!/usr/bin/python
# -*- coding: utf-8 -*-

from code.Background import Background
from code.Enemy import Enemy
from code.Player import Player
from code.Enemy import Enemy3
from code.Const import WIN_WIDTH, WIN_HEIGHT, LEVEL3_BG_COUNT
import random



class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str):
        match entity_name:
            case 'Level1Bg':
                list_bg = []
                for i in range(7):  # level1bg images number
                    list_bg.append(Background(f'Level1Bg{i}', (0, 0)))
                    list_bg.append(Background(f'Level1Bg{i}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Level2Bg':
                list_bg = []
                for i in range(4):  # temos Level2Bg0..Level2Bg3
                    list_bg.append(Background(name=f'Level2Bg{i}', position=(0, 0)))
                    list_bg.append(Background(name=f'Level2Bg{i}', position=(WIN_WIDTH, 0)))
                return list_bg

            case 'Level3Bg':
                list_bg = []
                for i in range(LEVEL3_BG_COUNT):
                    list_bg.append(Background(name=f'Level3Bg{i}', position=(0, 0)))
                    list_bg.append(Background(name=f'Level3Bg{i}', position=(WIN_WIDTH, 0)))
                return list_bg
            case 'Enemy3':
                x = WIN_WIDTH + 10
                y = random.randint(40, WIN_HEIGHT - 40)
                return Enemy3(x, y)

            case 'Player1':
                return Player('Player1', (10, WIN_HEIGHT / 2 - 30))
            case 'Player2':
                return Player('Player2', (10, WIN_HEIGHT / 2 + 30))
            case 'Enemy1':
                return Enemy('Enemy1', (WIN_WIDTH + 10, random.randint(40, WIN_HEIGHT - 40)))
            case 'Enemy2':
                return Enemy('Enemy2', (WIN_WIDTH + 10, random.randint(40, WIN_HEIGHT - 40)))
