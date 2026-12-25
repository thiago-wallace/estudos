# custom tkinter
'''
https://customtkinter.tomschimansky.com/
https://pypi.org/project/customtkinter/

Obs: No Arch Linux, foi necessário instalar o pacote 'tk' pelo pacman
'''

import customtkinter
from tkinter import messagebox
from decimal import Decimal, InvalidOperation

app = customtkinter.CTk()
app.title('Soma')

label_numero_1 = customtkinter.CTkLabel(
    app, text='Digite o primeiro número', justify='right')
label_numero_2 = customtkinter.CTkLabel(
    app, text='Digite o segundo número', justify='right')
label_soma = customtkinter.CTkLabel(app, text='Soma', justify='right')
entry_numero_1 = customtkinter.CTkEntry(app)
entry_numero_2 = customtkinter.CTkEntry(app)
entry_soma = customtkinter.CTkEntry(app, state='disable')
botao_somar = customtkinter.CTkButton(app, text='Somar')
botao_limpar = customtkinter.CTkButton(app, text='Limpar')

padx = 5
pady = 5
label_numero_1.grid(row=0, column=0, padx=padx, pady=pady)
label_numero_2.grid(row=1, column=0, padx=padx, pady=pady)
label_soma.grid(row=2, column=0, padx=padx, pady=pady)
entry_numero_1.grid(row=0, column=1, padx=padx, pady=pady)
entry_numero_2.grid(row=1, column=1, padx=padx, pady=pady)
entry_soma.grid(row=2, column=1, padx=padx, pady=pady)
botao_somar.grid(row=3, column=0, padx=padx, pady=pady)
botao_limpar.grid(row=3, column=1, padx=padx, pady=pady)


def limpar():
    entry_numero_1.delete(0, 'end')
    entry_numero_2.delete(0, 'end')
    entry_soma.configure(state='normal')
    entry_soma.delete(0, 'end')
    entry_soma.configure(state='disable')


def somar():
    entry_soma.delete(0, 'end')
    valor_1 = entry_numero_1.get()
    valor_2 = entry_numero_2.get()
    try:
        numero_1 = Decimal(valor_1)
        numero_2 = Decimal(valor_2)
    except InvalidOperation:
        messagebox.showerror(message='Número inválido')
        return
    soma = numero_1 + numero_2
    entry_soma.configure(state='normal')
    entry_soma.insert(0, soma)
    entry_soma.configure(state='disable')
    print(soma)


botao_limpar.configure(command=limpar)
botao_somar.configure(command=somar)

app.mainloop()
