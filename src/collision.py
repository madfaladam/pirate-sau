from src.config import TREASURE_RADIUS

def check_collision(self):

    player = self.game.player.node.getPos()

    remove=[]

    for treasure in self.treasures:

        if (player-treasure.node.getPos()).length() < TREASURE_RADIUS:

            treasure.node.removeNode()

            remove.append(treasure)

            self.game.ui.add_score(1)

    for t in remove:

        self.treasures.remove(t)