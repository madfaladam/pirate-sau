import math
from src.config import (
    PLAYER_START_POS,
    PLAYER_SPEED,
    PLAYER_ROTATE_SPEED,
    WORLD_HALF_HEIGHT,
    WORLD_HALF_WIDTH
)

class Player:

    def __init__(self, game):

        self.game = game

        self.node = self.game.render.attachNewNode("Player")
        self.node.setPos(0, 0, 0)

        self.model = self.game.loader.loadModel(
            "assets/models/ship-pirate-large"
        )
        
        self.tex = self.game.loader.loadTexture(
            "assets/models/Textures/colormap.png"
        )

        self.model.setTexture(self.tex, 1)
        self.model.ls()

        self.model.reparentTo(self.node)

        self.node.setPos(PLAYER_START_POS)

        self.model.setScale(1)
        self.model.setH(180)   # or -90, depending on the asset
        self.model.setP(90)

        # print("Heading:", self.node.getH())
        # print("Pos:", self.node.getPos())

    def update(self, dt):

        self.handle_rotation(dt)

        self.handle_movement(dt)

        self.wrap_screen()
        
        # print("Heading:", self.node.getH())
        # print("Pos:", self.node.getPos())

    def handle_rotation(self, dt):

        h = self.node.getH()

        if self.game.keys["a"]:
            h += PLAYER_ROTATE_SPEED * dt

        if self.game.keys["d"]:
            h -= PLAYER_ROTATE_SPEED * dt

        self.node.setH(h)

    def handle_movement(self, dt):

        if not self.game.keys["w"]:
            return

        forward = self.node.getQuat().getForward()

        forward.setZ(0)
        forward.normalize()

        self.node.setPos(
            self.node.getPos() +
            forward * PLAYER_SPEED * dt
        )

    def wrap_screen(self):

        pos = self.node.getPos()

        if pos.x > WORLD_HALF_WIDTH:
            pos.x = -WORLD_HALF_WIDTH
        elif pos.x < -WORLD_HALF_WIDTH:
            pos.x = WORLD_HALF_WIDTH

        if pos.y > WORLD_HALF_HEIGHT:
            pos.y = -WORLD_HALF_HEIGHT
        elif pos.y < -WORLD_HALF_HEIGHT:
            pos.y = WORLD_HALF_HEIGHT

        self.node.setPos(pos)