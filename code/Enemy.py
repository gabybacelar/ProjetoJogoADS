#!/usr/bin/python
# -*- coding: utf-8 -*-
from code.Const import ENTITY_SPEED, ENTITY_SHOT_DELAY, WIN_WIDTH, WIN_HEIGHT
from code.EnemyShot import EnemyShot
from code.Entity import Entity
import pygame, random
from code.Const import ENEMY3_IMAGE, ENEMY3_SHOT_IMAGE, ENEMY3_SPEED_X, ENEMY3_SPEED_Y, ENEMY3_HEALTH, ENEMY3_DAMAGE, ENEMY3_SHOOT_INTERVAL, ENEMY3_BULLET_VX


class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.shot_delay = ENTITY_SHOT_DELAY[self.name]

    def move(self):
        self.rect.centerx -= ENTITY_SPEED[self.name]

    def shoot(self):
        self.shot_delay -= 1
        if self.shot_delay == 0:
            self.shot_delay = ENTITY_SHOT_DELAY[self.name]
            return EnemyShot(name=f'{self.name}Shot', position=(self.rect.centerx, self.rect.centery))

# Enemy3
class Enemy3(Entity):
    def __init__(self, x, y):
        super().__init__(name='Enemy3', position=(x, y))

        try:
            image = pygame.image.load(ENEMY3_IMAGE).convert_alpha()
        except Exception:
            image = pygame.Surface((40, 40), pygame.SRCALPHA)

        self.surf = image
        self.rect = self.surf.get_rect(topleft=(x, y))

        self.vx = -abs(ENEMY3_SPEED_X)
        self.base_vy = abs(ENEMY3_SPEED_Y)
        self.vy = self.base_vy
        self.health = ENEMY3_HEALTH
        self.damage = ENEMY3_DAMAGE

        try:
            self.bullet_image = pygame.image.load(ENEMY3_SHOT_IMAGE).convert_alpha()
        except Exception:
            self.bullet_image = pygame.Surface((8,4), pygame.SRCALPHA)

        self.shoot_timer = 0
        self.shoot_interval = ENEMY3_SHOOT_INTERVAL
        self.vertical_dir = 1

    def update(self, screen_rect):
        # movimento
        self.rect.x += self.vx
        self.rect.y += int(self.vy * self.vertical_dir)

        # colisão topo/baixo inverte direção
        if self.rect.bottom >= screen_rect.bottom:
            self.rect.bottom = screen_rect.bottom
            self.vertical_dir = -1
            self.vy = self.base_vy
        elif self.rect.top <= screen_rect.top:
            self.rect.top = screen_rect.top
            self.vertical_dir = 1
            self.vy = self.base_vy * 2

        if self.vertical_dir == 1 and self.vy != self.base_vy:
            self.vy = self.base_vy

        # timer de tiro
        self.shoot_timer += 1
        return self.shoot_timer >= self.shoot_interval

    def move(self):
        surf = pygame.display.get_surface()
        screen_rect = surf.get_rect() if surf else pygame.Rect(0, 0, WIN_WIDTH, WIN_HEIGHT)
        return self.update(screen_rect)

    def shoot(self):
        if self.shoot_timer >= self.shoot_interval:
            self.shoot_timer = 0
            try:
                shot = EnemyShot(name='Enemy3Shot', position=(self.rect.left - 8, self.rect.centery))
                if hasattr(shot, 'vx'):
                    shot.vx = ENEMY3_BULLET_VX
                return shot
            except Exception:
                return None
        return None

    def take_damage(self, amount):
        self.health -= amount
        return self.health <= 0

