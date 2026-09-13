import PyQt6
import sys
from PyQt6.QtWidgets import QMainWindow, QApplication, QFileDialog, QMessageBox
import design


class ExampleWindow(QMainWindow,design.Ui_mainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.file_manager = FileManager(self)
        self.initial_text = ""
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
        if not open_file_path:
            return
        opened_content = self.opener(open_file_path)
        changes = self.verification_of_changes()
        if changes == "save_changes":
            self.save_file()
            self.main_window.text_area.setPlainText(opened_content)
        elif changes == "don't_save_changes":
            self.main_window.text_area.setPlainText(opened_content)
        self.main_window.initial_text = opened_content
        self.file_path = open_file_path

    def verification_of_changes(self):
        current_content = self.main_window.text_area.toPlainText()
        if self.main_window.initial_text != current_content:
            bool_save_file_answ = QMessageBox.question(self.main_window,"Сохранение",
                                                       "Сохранить текущий файл?")    
            if bool_save_file_answ == QMessageBox.StandardButton.Yes:
                return "save_changes"
            else:
                return "don't_save_changes"
        else: 
            return "don't_save_changes"
                
    def opener(self, open_file_path):
        try:
            with open(open_file_path, 'r', encoding = 'utf-8') as file:
                open_content = file.read()
        except UnicodeDecodeError:
            QMessageBox.warning(self.main_window,"Ошибка", "Неккоректный тип файла")
        return open_content


        
    def new_file(self):
        if self.verification_of_changes() == "save_changes":
            self.save_file()
        else:
            self.main_window.text_area.clear()
        self.main_window.initial_text = ""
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
            self.main_window.initial_text = save_context 
        except UnboundLocalError:
            print('cannot access save_file_path')



            


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ExampleWindow()
    window.show()
    app.exec()
    
