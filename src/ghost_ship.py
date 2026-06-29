from panda3d.core import Vec3
import math
from src.config import GHOST_SPEED

class GhostShip:

    def __init__(self, game, pos, direction):

        self.game = game

        self.node = game.render.attachNewNode("Ghost")

        self.model = game.loader.loadModel(
            "assets/models/ship-ghost"
        )

        tex = game.loader.loadTexture(
            "assets/models/Textures/colormap.png"
        )

        self.model.setTexture(tex, 1)

        self.model.reparentTo(self.node)

        self.model.setP(90)
        #self.model.setH(180)

        self.node.setPos(pos)

        self.direction = direction.normalized()

         # Rotate the ghost to face its movement direction
        heading = math.degrees(
            math.atan2(
                self.direction.x,
                -self.direction.y
            )
        )

        self.node.setH(heading)
        
    def update(self, dt):

        self.node.setPos(
            self.node.getPos() +
            self.direction * GHOST_SPEED * dt
        )