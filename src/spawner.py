import random

from src.config import (
    TREASURE_RESPAWN_TIME,
    TREASURE_MAX,
    MAP_HEIGHT,
    MAP_WIDTH,
    TREASURE_RADIUS
)

from src.treasure import Treasure
from src.helper.check_collide import is_colliding

class TreasureSpawner:

    def __init__(self,game):

        self.game = game

        self.treasures=[]

        self.timer=0

    def update(self,dt):

        self.timer += dt

        if self.timer >= TREASURE_RESPAWN_TIME:

            self.timer = 0

            if len(self.treasures) < TREASURE_MAX:

                self.spawn()

        self.check_collision()

    def spawn(self):

        x = random.uniform(
            -MAP_WIDTH/2,
             MAP_WIDTH/2
        )

        y = random.uniform(
            -MAP_HEIGHT/2,
             MAP_HEIGHT/2
        )

        chest = Treasure(
            self.game,
            x,
            y
        )

        self.treasures.append(chest)

    def check_collision(self):

        player_pos = self.game.player.node.getPos()

        collected = []

        for treasure in self.treasures:

            if is_colliding(
                self.game.player.node,
                treasure.node,
                TREASURE_RADIUS
                ):

                treasure.node.removeNode()
                collected.append(treasure)
                self.game.ui.add_score(1)

        for treasure in collected:
            self.treasures.remove(treasure)