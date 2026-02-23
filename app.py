from dotenv import load_dotenv
from pathlib import Path
from block_pc import BlockPC
import os
from wait_action import WaitAction
import threading
import time

load_dotenv()

PASSWORD = os.getenv('PASSWORD')
PATH_FILE = Path(__file__).parent
PATH_IMG = PATH_FILE / 'image'


class App:
    def __init__(self, img=PATH_IMG / 'img.gif', password=PASSWORD):
        self.password = password
        self.img = img
        self.block = None
        self.monitoring_pc = None

    def _on_block_close(self, unlocked: bool):
        if unlocked:
            print("Senha correta. Encerrando o programa...")
            os._exit(0)
        else:
            print("Nenhuma interação em 10s. Voltando ao standby...")
            self.monitoring_pc.reset()

    def execute(self):
        self.block = BlockPC(
            password=self.password,
            image_meme=self.img,
            on_close=self._on_block_close
        )
        self.monitoring_pc = WaitAction(self.block.create_screen_block)

        # Guarda referência na mesma variável que o reset usa
        self.monitoring_pc._thread = threading.Thread(
            target=self.monitoring_pc.monitoring, daemon=True
        )
        self.monitoring_pc._thread.start()

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("Encerrando...")
            os._exit(0)


if __name__ == '__main__':
    app = App()
    app.execute()