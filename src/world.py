from panda3d.core import (
    CardMaker,
    TextureStage,
    SamplerState,
    AmbientLight,
    DirectionalLight,
    Vec4
)

from src.config import MAP_WIDTH, MAP_HEIGHT, OCEAN_PADDING

class World:

    def __init__(self, game):

        self.game = game

        self.load_ocean()

        self.setup_light()

    def load_ocean(self):

        half_width = MAP_WIDTH * 0.5 + OCEAN_PADDING
        half_height = MAP_HEIGHT * 0.5 + OCEAN_PADDING


        cm = CardMaker("Ocean")
        cm.setFrame(
            -half_width,
            half_width,
            -half_height,
            half_height
        )
        self.node = self.game.render.attachNewNode(cm.generate())
        self.node.setP(-90)

        texture = self.game.loader.loadTexture(
            "assets/models/Textures/water_blue_texture.png"
        )

        texture.setWrapU(SamplerState.WM_repeat)
        texture.setWrapV(SamplerState.WM_repeat)

        self.node.setTexture(texture)
        self.node.setTexScale(TextureStage.getDefault(), 8, 8)


    def setup_light(self):

        ambient = AmbientLight("ambient")

        ambient.setColor(Vec4(0.7, 0.7, 0.7, 1))

        ambient_np = self.game.render.attachNewNode(ambient)

        self.game.render.setLight(ambient_np)

        sun = DirectionalLight("sun")

        sun.setColor(Vec4(1,1,1,1))

        sun_np = self.game.render.attachNewNode(sun)

        sun_np.setHpr(-45,-45,0)

        self.game.render.setLight(sun_np)