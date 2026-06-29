import random

from panda3d.core import Vec3

from src.ghost_ship import GhostShip

from src.config import *

class GhostManager:

    def __init__(self, game):

        self.game = game

        self.ghosts = []

        self.timer = 0

    def update(self, dt):

        self.timer += dt

        if self.timer >= GHOST_SPAWN_INTERVAL:

            self.timer = 0

            if len(self.ghosts) < MAX_GHOSTS:

                self.spawn()

        remove = []

        for ghost in self.ghosts:

            ghost.update(dt)

            if self.hit_player(ghost):

                self.game.ui.add_score(2)

                ghost.node.removeNode()

                remove.append(ghost)

                continue

            if self.outside_map(ghost):

                ghost.node.removeNode()

                remove.append(ghost)

        for g in remove:

            self.ghosts.remove(g)

    def spawn(self):

        edge = random.randint(0,3)

        if edge == 0:

            pos = Vec3(-MAP_WIDTH/2, random.uniform(-MAP_HEIGHT/2, MAP_HEIGHT/2),0)

            direction = Vec3(1,0,0)

        elif edge == 1:

            pos = Vec3(MAP_WIDTH/2, random.uniform(-MAP_HEIGHT/2, MAP_HEIGHT/2),0)

            direction = Vec3(-1,0,0)

        elif edge == 2:

            pos = Vec3(random.uniform(-MAP_WIDTH/2, MAP_WIDTH/2), MAP_HEIGHT/2,0)

            direction = Vec3(0,-1,0)

        else:

            pos = Vec3(random.uniform(-MAP_WIDTH/2, MAP_WIDTH/2), -MAP_HEIGHT/2,0)

            direction = Vec3(0,1,0)

        self.ghosts.append(
            GhostShip(
                self.game,
                pos,
                direction
            )
        )

    def hit_player(self, ghost):

        player = self.game.player.node.getPos()

        return (
            player -
            ghost.node.getPos()
        ).length() <= GHOST_RADIUS
    
    def outside_map(self, ghost):

        pos = ghost.node.getPos()

        return (
            pos.x < -MAP_WIDTH/2-5 or
            pos.x > MAP_WIDTH/2+5 or
            pos.y < -MAP_HEIGHT/2-5 or
            pos.y > MAP_HEIGHT/2+5
        )