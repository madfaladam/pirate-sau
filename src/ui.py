from direct.gui.OnscreenText import OnscreenText

class UI:

    def __init__(self):

        self.score = 0

        self.scoreText = OnscreenText(
            text="Score: 0",
            pos=(1.28,0.8),
            align=1,
            scale=0.2,
            mayChange=True
        )

    def add_score(self,value):

        self.score += value

        self.scoreText.setText(
            f"Score: {self.score}"
        )