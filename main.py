import sys
import pyautogui
from PyQt5.QtWidgets import QApplication
from vision_core.video_analyzer import VideoAnalyzer
from decision_core.editing_planner import EditingPlanner
from control_core.resolve_controller import ResolveController
from ui.main_window import MainWindow

class AICore:
    def __init__(self):
        self.vision = VideoAnalyzer()
        self.decision = EditingPlanner()
        self.control = ResolveController()
        self.knowledge_base = LocalKnowledge()

class MainApplication:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.ai_core = AICore()
        self.main_window = MainWindow(self.ai_core)

    def run(self):
        self.main_window.show()
        sys.exit(self.app.exec_())

if __name__ == "__main__":
    main_app = MainApplication()
    main_app.run()