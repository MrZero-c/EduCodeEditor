import PyQt6
import sys
from PyQt6.QtWidgets import QMainWindow, QApplication, QFileDialog
import design

class ExampleWindow(QMainWindow,design.Ui_mainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.file_manager = FileManager(self)
        self.bind_menu_button()


    def bind_menu_button(self):
        self.open_file.triggered.connect(self.file_manager.open_file)
        self.new_file.triggered.connect(self.file_manager.new_file)
        self.save_file.triggered.connect(self.file_manager.save_file)



class FileManager(design.Ui_mainWindow):
    def __init__(self, main_window):
        self.main_window = main_window
        self.file_path = None

    def open_file(self):
        open_file_path, _ = QFileDialog.getOpenFileName()
        if open_file_path[0]:
            with open(open_file_path, 'r', encoding = 'utf-8') as file:
                open_content = file.read()
                self.main_window.text_area.setPlainText(open_content)
                self.file_path = open_file_path
        

    def new_file(self):
        self.main_window.text_area.clear()
        self.file_path = None 

    def save_file(self):
        if not self.file_path:
            save_file_path, _ = QFileDialog.getSaveFileName()
        else:
            save_file_path = self.file_path
        try:
            if save_file_path:
                with open(save_file_path, 'w', encoding = 'utf-8') as file:
                    save_context = self.main_window.text_area.toPlainText()
                    file.write(save_context)
                    print(save_context)
        except UnboundLocalError:
            print('cannot access save_file_path')



            


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ExampleWindow()
    window.show()
# 3. Get text with Markdown formatting
    app.exec()
    
