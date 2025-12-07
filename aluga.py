from tkinter import *
from tkinter import ttk, messagebox

Janela = Tk()
Janela.title("Aluguel de Quadras")

Frame = ttk.Frame(Janela, padding=5)
Frame.grid()

tabela = ("Local", 'Tipo', "Preço", "Horário", "Disponibilidade")
table = ttk.Treeview(Frame, columns=tabela, show="headings")

table.tag_configure("Disponível", background="#d4ffd4")
table.tag_configure("Reservada", background="#ffd4d4")

for t in tabela:
    table.heading(t, text=t, command=lambda c=t: ordenar(c))

table.insert("", "end", values=("Jaraguá","Futsal", "1000", "16h às 22h", "Disponível"), tags=("Disponível"))
table.insert("", "end", values=("Vila Madalena","Grama", "1500", "16h às 22h", "Disponível"), tags=("Disponível"))
table.insert("", "end", values=("Perus","Futsal", "1200", "19h às 23h", "Disponível"), tags=("Disponível"))
table.insert("", "end", values=("Pirituba","Grama", "1200", "19h às 23h", "Disponível"), tags=("Disponível"))

table.pack(pady=10, padx=10)

def Alugar():
    selecionou = table.selection()
    if not selecionou:
        messagebox.showwarning("Aviso", "Nenhuma quadra selecionada, selecione uma para alugar")
        return
    
    quadra = selecionou[0]
    lista = list(table.item(quadra, "values"))

    if lista[4] == "Reservada":
        messagebox.showinfo("Aviso", "Está quadra já está reservada, escolha outra quadra ou espere até a disponibilidade")
        return
    
    lista[4] = "Reservada"
    table.item(quadra, values=lista, tags=("Reservada"))

    messagebox.showinfo("Obrigado!", f"Quadra de {lista[0]} alugada" )


filter = False
itensNãoFiltrados = []

def Filtro():
    global itensNãoFiltrados, filter

    if not filter:
        itensNãoFiltrados = []

        for item in table.get_children():
            valores = table.item(item, "values")
            disponibilidade = valores[4]
            if disponibilidade == "Reservada":
                itensNãoFiltrados.append(item)
                table.detach(item)

        btnFiltro.config(text="Remover filtro")
        filter = True

    else:
        for item in itensNãoFiltrados:
            table.reattach(item, "", "end")

        itensNãoFiltrados.clear()
        btnFiltro.config(text="Filtar Disponiveis")
        filter = False

def ordenar(coluna):
    dados = [(table.set(k, coluna), k) for k in table.get_children("")]
    dados.sort()

    for index, (val, k) in enumerate(dados):
        table.move(k, '', index)


btnFiltro = ttk.Button(Frame, text="Filtar Disponiveis", command=lambda: Filtro())
btnFiltro.pack(side=BOTTOM, pady=10)
btnAluguel = ttk.Button(Frame, text="Alugar", command=lambda:Alugar()).pack(side=BOTTOM, pady=10)



Janela.mainloop()