import PyQt6
import sys
from PyQt6.QtWidgets import QMainWindow, QApplication, QFileDialog, QMessageBox
import design


class ExampleWindow(QMainWindow,design.Ui_mainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.api = Api(self)
        self.file_manager = FileManager(self.api)
        self.bind_menu_button()

    def bind_menu_button(self):
        self.open_file.triggered.connect(self.file_manager.open_file)
        self.new_file.triggered.connect(self.file_manager.new_file)
        self.save_file.triggered.connect(lambda : self.file_manager.save_file(False))
        self.save_file_as.triggered.connect(lambda : self.file_manager.save_file(True))


class Api():
    def __init__(self, main_window):
        self.main_window = main_window
        self.initial_text = ""

    def get_text(self):
        return self.main_window.text_area.toPlainText()

    def set_text(self, text):
        self.main_window.text_area.setPlainText(text)

    def set_initial_text(self, new_initial_text):
        self.initial_text = new_initial_text

    def get_initial_text(self):
        return self.initial_text

    def question_message_box(self, title, text):
        return QMessageBox.question(self.main_window, title, text,
                                    QMessageBox.StandardButton.Yes |
                                    QMessageBox.StandardButton.No |
                                    QMessageBox.StandardButton.Cancel)

    def warning_message_box(self, title, text):
        QMessageBox.warning(self.main_window, title, text)

    def get_open_file_path(self):
        return QFileDialog.getOpenFileName()
    
    def get_save_file_path(self):
        return QFileDialog.getSaveFileName()
        


class FileManager():
    def __init__(self, api):
        self.api = api
        self.file_path = None

    def open_file(self):
        open_file_path, _ = self.api.get_open_file_path()
        if not open_file_path:
            return
        opened_content = self.opener(open_file_path)
        changes = self.verification_of_changes()
        if changes == "save_changes":
            self.save_file(False)
            self.api.set_text(opened_content)
        elif changes == "don't_save_changes":
            self.api.set_text(opened_content)
        elif changes == "cancel":
            return 
        self.api.set_initial_text(opened_content)
        self.file_path = open_file_path

    def verification_of_changes(self):
        current_content = self.api.get_text()
        if self.api.get_initial_text() != current_content:
            bool_save_file_answ = self.api.question_message_box("Сохранение",
                                                     "Сохранить текущий файл?")
            if bool_save_file_answ == QMessageBox.StandardButton.Yes:
                return "save_changes"
            elif bool_save_file_answ == QMessageBox.StandardButton.No:
                return "don't_save_changes"
            elif bool_save_file_answ == QMessageBox.StandardButton.Cancel:
                return "cancel"
        else: 
            return "don't_save_changes"
                
    def opener(self, open_file_path):
        try:
            with open(open_file_path, 'r', encoding = 'utf-8') as file:
                open_content = file.read()
        except UnicodeDecodeError:
            self.api.warning_message_box("Ошибка", "Неккоректный тип файла")
            return 
        return open_content

    def new_file(self):
        changes = self.verification_of_changes()
        if changes == "save_changes":
            self.save_file(False)
        elif changes == "cancel":
            return
        else:
            self.api.set_text("")
        self.api.set_initial_text("")
        self.file_path = None 

    def save_file(self, save_as):
        if save_as:
            self.file_path = None
        if not self.file_path:
            save_file_path, _ = self.api.get_save_file_path()
        else:
            save_file_path = self.file_path
        try:
            if save_file_path:
                with open(save_file_path, 'w', encoding = 'utf-8') as file:
                    save_context = self.api.get_text()
                    file.write(save_context)
            self.api.set_initial_text(save_context) 
        except UnboundLocalError:
            print('cannot access save_file_path')



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ExampleWindow()
    window.show()
    app.exec()
    
