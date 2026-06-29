import random

class Treasure:

    def __init__(self,game,x,y):

        self.game = game

        self.node = game.loader.loadModel(
            "assets/models/chest"
        )

        tex = game.loader.loadTexture(
            "assets/models/Textures/colormap.png"
        )

        self.node.setTexture(tex,1)

        self.node.reparentTo(game.render)

        self.node.setScale(2)

        self.node.setP(90)

        self.node.setPos(x,y,0)