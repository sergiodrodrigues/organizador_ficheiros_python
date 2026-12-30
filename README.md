# Organizador de ficheiros

Aplicação simples em Python com interface gráfica para organizar ficheiros
em subpastas com base na extensão.

Por exemplo, ficheiros `.jpg` vão para uma pasta `jpg`, ficheiros `.pdf`
para uma pasta `pdf`, e ficheiros sem extensão para `sem_extensao`.

## Funcionalidades

- Interface gráfica feita com `tkinter`.
- Escolha da pasta através de uma janela do sistema.
- Pré-visualização dos movimentos antes de organizar.
- Confirmação antes de mover os ficheiros.
- Evita substituir ficheiros existentes, acrescentando um número ao nome
  quando necessário.
- Organiza apenas os ficheiros diretamente dentro da pasta escolhida;
  não percorre as subpastas.

## Requisitos

- Python 3.8 ou superior.
- `tkinter`, incluído normalmente nas instalações do Python.

Em algumas distribuições Linux, pode ser necessário instalar o pacote `python3-tk` através do gestor de pacotes do sistema.

## Como executar

1. Clona este repositório ou transfere os ficheiros.
2. Abre um terminal na pasta do projeto.
3. Executa:

`python organizador_ficheiros.py`

#### Em alguns sistemas, o comando pode ser:

`python3 organizador_ficheiros.py`

- Clica em Escolher pasta.

Confere a pré-visualização.

- Clica em Organizar ficheiros e confirma a operação.

## Segurança

- O programa não move ficheiros até confirmares a operação na interface.
- Ainda assim, é boa prática manter uma cópia de segurança dos ficheiros importantes antes de os reorganizar.
