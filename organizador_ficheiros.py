# feito por sergiodrodrigues

from pathlib import Path
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


pasta_escolhida = None
plano_atual = []


def destino_disponivel(destino, reservados):
    """Escolhe um destino que não substitua ficheiros existentes."""
    candidato = destino
    contador = 1

    while candidato.exists() or candidato in reservados:
        candidato = destino.with_name(
            f"{destino.stem}_{contador}{destino.suffix}"
        )
        contador += 1

    reservados.add(candidato)
    return candidato


def criar_plano(pasta):
    """Cria uma lista de movimentos sem alterar ficheiros."""
    plano = []
    reservados = set()

    for ficheiro in sorted(pasta.iterdir()):
        if not ficheiro.is_file():
            continue

        categoria = ficheiro.suffix.lstrip(".").lower() or "sem_extensao"
        pasta_destino = pasta / categoria

        if pasta_destino.exists() and not pasta_destino.is_dir():
            raise NotADirectoryError(
                f"Já existe um ficheiro chamado '{categoria}' "
                "onde deveria ser criada uma pasta."
            )

        destino = destino_disponivel(
            pasta_destino / ficheiro.name,
            reservados,
        )
        plano.append((ficheiro, destino))

    return plano


def atualizar_lista():
    global plano_atual

    lista.delete(*lista.get_children())
    plano_atual = []

    if pasta_escolhida is None:
        return

    try:
        plano_atual = criar_plano(pasta_escolhida)
    except OSError as erro:
        messagebox.showerror("Erro na pré-visualização", str(erro))
        return

    if not plano_atual:
        lista.insert("", "end", values=("Não há ficheiros para organizar.", ""))
        return

    for origem, destino in plano_atual:
        lista.insert(
            "",
            "end",
            values=(
                origem.name,
                str(destino.relative_to(pasta_escolhida)),
            ),
        )


def escolher_pasta():
    global pasta_escolhida

    caminho = filedialog.askdirectory(title="Escolhe a pasta a organizar")
    if caminho:
        pasta_escolhida = Path(caminho)
        etiqueta_pasta.config(text=str(pasta_escolhida))
        atualizar_lista()


def organizar_ficheiros():
    if pasta_escolhida is None:
        messagebox.showwarning(
            "Escolhe uma pasta",
            "Seleciona primeiro uma pasta.",
        )
        return

    try:
        # Atualiza o plano para considerar alterações feitas desde a pré-visualização.
        plano = criar_plano(pasta_escolhida)
    except OSError as erro:
        messagebox.showerror("Não foi possível organizar", str(erro))
        return

    if not plano:
        messagebox.showinfo("Nada para organizar", "Não há ficheiros para mover.")
        atualizar_lista()
        return

    confirmar = messagebox.askyesno(
        "Confirmar organização",
        f"Vão ser organizados {len(plano)} ficheiros. Continuar?",
    )
    if not confirmar:
        return

    try:
        for origem, destino in plano:
            if not origem.is_file():
                continue

            destino.parent.mkdir(parents=True, exist_ok=True)

            # Se o destino passou a existir desde a pré-visualização,
            # escolhe outro nome em vez de o substituir.
            reservados = set()
            destino = destino_disponivel(destino, reservados)

            shutil.move(str(origem), str(destino))

        messagebox.showinfo("Concluído", "Os ficheiros foram organizados.")
    except OSError as erro:
        messagebox.showerror(
            "Erro ao mover ficheiros",
            f"Não foi possível concluir a organização:\n{erro}",
        )

    atualizar_lista()


janela = tk.Tk()
janela.title("Organizador de ficheiros")
janela.geometry("760x460")

tk.Button(
    janela,
    text="Escolher pasta",
    command=escolher_pasta,
).pack(pady=10)

etiqueta_pasta = tk.Label(
    janela,
    text="Nenhuma pasta selecionada",
    wraplength=720,
)
etiqueta_pasta.pack(pady=5)

area_lista = tk.Frame(janela)
area_lista.pack(fill="both", expand=True, padx=10, pady=10)

lista = ttk.Treeview(
    area_lista,
    columns=("ficheiro", "destino"),
    show="headings",
)
lista.heading("ficheiro", text="Ficheiro")
lista.heading("destino", text="Destino")
lista.column("ficheiro", width=250)
lista.column("destino", width=450)

barra = ttk.Scrollbar(
    area_lista,
    orient="vertical",
    command=lista.yview,
)
lista.configure(yscrollcommand=barra.set)

lista.pack(side="left", fill="both", expand=True)
barra.pack(side="right", fill="y")

tk.Button(
    janela,
    text="Atualizar pré-visualização",
    command=atualizar_lista,
).pack(side="left", padx=15, pady=10)

tk.Button(
    janela,
    text="Organizar ficheiros",
    command=organizar_ficheiros,
).pack(side="right", padx=15, pady=10)

janela.mainloop()
