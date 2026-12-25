from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PySide6.QtCore import Qt
from decimal import Decimal, InvalidOperation

app = QApplication()
janela = QMainWindow()

central_widget = QWidget()
grid_layout = QGridLayout()
janela.setCentralWidget(central_widget)
central_widget.setLayout(grid_layout)

label_numero_1 = QLabel('Digite o primeiro número')
label_numero_2 = QLabel('Digite o segundo número')
label_soma = QLabel('Soma')
line_numero_1 = QLineEdit()
line_numero_2 = QLineEdit()
line_soma = QLineEdit()
botao_somar = QPushButton('Somar')
botao_limpar = QPushButton('Limpar')

grid_layout.addWidget(label_numero_1, 0, 0)
grid_layout.addWidget(label_numero_2, 1, 0)
grid_layout.addWidget(label_soma, 2, 0)
grid_layout.addWidget(line_numero_1, 0, 1)
grid_layout.addWidget(line_numero_2, 1, 1)
grid_layout.addWidget(line_soma, 2, 1)
grid_layout.addWidget(botao_somar, 3, 0)
grid_layout.addWidget(botao_limpar, 3, 1)

janela.setWindowTitle('Soma')
label_numero_1.setAlignment(Qt.AlignmentFlag.AlignRight)
label_numero_2.setAlignment(Qt.AlignmentFlag.AlignRight)
label_soma.setAlignment(Qt.AlignmentFlag.AlignRight)
line_soma.setReadOnly(True)


def limpar():
    line_numero_1.clear()
    line_numero_2.clear()
    line_soma.clear()


def somar():
    valor_1 = line_numero_1.text()
    valor_2 = line_numero_2.text()
    try:
        numero_1 = Decimal(valor_1)
        numero_2 = Decimal(valor_2)
    except InvalidOperation:
        msg_box = QMessageBox()
        msg_box.setText('Número inválido')
        msg_box.setIcon(QMessageBox.Icon.Critical)
        msg_box.exec()
        return
    soma = numero_1 + numero_2
    line_soma.setText(str(soma))


botao_limpar.clicked.connect(limpar)
botao_somar.clicked.connect(somar)

janela.show()
app.exec()
