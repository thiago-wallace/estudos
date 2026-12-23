from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PySide6.QtCore import Qt


class Janela(QMainWindow):
    def __init__(self, *args):
        super().__init__(*args)

        self.central_widget = QWidget()
        self.grid_layout = QGridLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.grid_layout)

        self.label_numero_1 = QLabel('Digite o primeiro número:')
        self.label_numero_2 = QLabel('Digite o segundo número:')
        self.label_soma = QLabel('Soma:')
        self.line_numero_1 = QLineEdit()
        self.line_numero_2 = QLineEdit()
        self.line_soma = QLineEdit()
        self.botao_somar = QPushButton('Calcular soma')
        self.botao_limpar = QPushButton('Limpar')

        self.grid_layout.addWidget(self.label_numero_1, 0, 0)
        self.grid_layout.addWidget(self.label_numero_2, 1, 0)
        self.grid_layout.addWidget(self.label_soma, 2, 0)
        self.grid_layout.addWidget(self.line_numero_1, 0, 1)
        self.grid_layout.addWidget(self.line_numero_2, 1, 1)
        self.grid_layout.addWidget(self.line_soma, 2, 1)
        self.grid_layout.addWidget(self.botao_somar, 3, 0)
        self.grid_layout.addWidget(self.botao_limpar, 3, 1)

        self.label_numero_1.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.label_numero_2.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.label_soma.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.line_soma.setReadOnly(True)


class Acoes():
    def __init__(self, janela: Janela):
        self._janela = janela
        self._janela.botao_limpar.clicked.connect(self._limpar)
        self._janela.botao_somar.clicked.connect(self._somar)

    def _limpar(self):
        self._janela.line_numero_1.clear()
        self._janela.line_numero_2.clear()
        self._janela.line_soma.clear()

    def _somar(self):
        valor_1 = self._janela.line_numero_1.text()
        valor_2 = self._janela.line_numero_2.text()
        try:
            x = float(valor_1)
            y = float(valor_2)
        except:
            msg_box = QMessageBox()
            msg_box.setText('Número(s) inválido(s)')
            msg_box.show()
            return
        soma = x + y
        self._janela.line_soma.setText(str(soma))


app = QApplication()
janela = Janela()
acoes = Acoes(janela)
janela.show()
app.exec()
