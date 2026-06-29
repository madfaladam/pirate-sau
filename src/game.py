from direct.showbase.ShowBase import ShowBase
from direct.showbase.ShowBaseGlobal import globalClock

from panda3d.core import WindowProperties

from src.world import World
from src.player import Player

from src.config import *
from src.spawner import TreasureSpawner
from src.ui import UI
from src.ghost_manager import GhostManager

class Game(ShowBase):

    def __init__(self):
        ShowBase.__init__(self)

        self.setup_window()

        self.disableMouse()

        self.world = World(self)

        self.player = Player(self)

        self.ui = UI()

        self.spawner = TreasureSpawner(self)
        
        self.ghostManager = GhostManager(self)

        self.setup_camera()

        self.set_control()

        self.taskMgr.add(self.update, "update")

    def setup_window(self):

        props = WindowProperties()

        props.setTitle(WINDOW_TITLE)
        props.setSize(WINDOW_WIDTH, WINDOW_HEIGHT)

        self.win.requestProperties(props)

    def setup_camera(self):

        self.camera.setPos(CAMERA_POS)
        self.camera.lookAt(CAMERA_LOOK_AT)

    def set_control(self):
        self.keys = {
            "w": False,
            "a": False,
            "d": False
        }

        self.accept("w", self.set_key, ["w", True])
        self.accept("w-up", self.set_key, ["w", False])

        self.accept("a", self.set_key, ["a", True])
        self.accept("a-up", self.set_key, ["a", False])

        self.accept("d", self.set_key, ["d", True])
        self.accept("d-up", self.set_key, ["d", False])
    
    def set_key(self, key, value):
        self.keys[key] = value

    def update(self, task):

        dt = globalClock.getDt()

        self.player.update(dt)

        self.spawner.update(dt)

        self.ghostManager.update(dt)

        return task.cont