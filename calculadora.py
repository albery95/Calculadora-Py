import tkinter as tk

def clicar(valor):
    atual = entrada.get()
    entrada.delete(0, tk.END)
    entrada.insert(0, atual + str(valor))

def limpar():
    entrada.delete(0, tk.END)

def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(resultado))

    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")

# Janela principal

janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x400")
janela.resizable(False, False)

# Campo de entrada

entrada = tk.Entry(
    janela,
    font=("Arial", 20),
    bd=5,
    relief=tk.RIDGE,
    justify="right"
)
entrada.pack(fill="x", padx=10, pady=10)

# Frame dos botões

frame = tk.Frame(janela)
frame.pack()

botoes = [
    ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
    ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
    ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
    ("0", 3, 0), (".", 3, 1), ("=", 3, 2), (",", 3, 3),
]

for (texto, linha, coluna) in botoes:
    if texto == "=":
        botao = tk.Button(
            frame,
            text=texto,
            width=5,
            height=2,
            font=("Arial", 14),
            command=calcular
        )
    else:
        botao = tk.Button(
            frame,
            text=texto,
            width=5,
            height=2,
            command=lambda t=texto: clicar(t)
        )
    botao.grid(row=linha, column=coluna, padx=2, pady=5)

# Botão limpar

botao_limpar = tk.Button(
    janela,
    text="limpar",
    width=25,
    height=2,
    font=("Arial", 12),
    command=limpar
)
botao_limpar.pack(pady=10)

janela.mainloop()