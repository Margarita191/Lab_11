from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
from tkinter.messagebox import *
from tkinter.colorchooser import askcolor


# --- Функції меню "Файл" ---
def new_file():
    text_area.delete(1.0, END)


def open_file():
    filepath = askopenfilename(filetypes=[("Текстові файли", "*.txt"), ("Усі файли", "*.*")])
    if filepath:
        with open(filepath, "r", encoding="utf-8") as file:
            text_area.delete(1.0, END)
            text_area.insert(END, file.read())


def save_file():
    filepath = asksaveasfilename(defaultextension=".txt", filetypes=[("Текстові файли", "*.txt")])
    if filepath:
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(text_area.get(1.0, END))


def exit_app():
    if askyesno("Вихід", "Закрити програму?"):
        root.destroy()


# --- Функції меню "Редагувати" ---
def cut_text():
    text_area.event_generate("<<Cut>>")


def copy_text():
    text_area.event_generate("<<Copy>>")


def paste_text():
    text_area.event_generate("<<Paste>>")


# --- Функції меню "Формат" ---
def change_text_color():
    color = askcolor(color=text_area["fg"], title="Колір тексту")[1]
    if color:
        text_area.configure(fg=color)


def change_background_color():
    color = askcolor(color=text_area["bg"], title="Колір фону")[1]
    if color:
        text_area.configure(bg=color)


# --- Функції меню "Довідка" ---
def show_about():
    showinfo("Про програму", "Блокнот v1.0\nАвтор: Сулима Маргаріта Андріївна")

def show_help():
    showinfo("Довідка", "Документація про діалогові вікна:\nhttps://docs.python.org/uk/3/library/dialog.html")


# --- Головне вікно ---
root = Tk()
root.title("Блокнот")
root.minsize(width=500, height=400)

# Текстова область
text_area = Text(root, undo=True, font=("Consolas", 11))
text_area.pack(fill=BOTH, expand=True)

# Головне меню
menu_bar = Menu(root)
root.config(menu=menu_bar)

# 1. Меню "Файл"
file_menu = Menu(menu_bar, tearoff=False)
menu_bar.add_cascade(label="Файл", menu=file_menu)
file_menu.add_command(label="Новий", command=new_file)
file_menu.add_command(label="Відкрити", command=open_file)
file_menu.add_command(label="Зберегти", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Вийти", command=exit_app)

# 2. Меню "Редагувати"
edit_menu = Menu(menu_bar, tearoff=False)
menu_bar.add_cascade(label="Редагувати", menu=edit_menu)
edit_menu.add_command(label="Вирізати", command=cut_text)
edit_menu.add_command(label="Копіювати", command=copy_text)
edit_menu.add_command(label="Вставити", command=paste_text)

# 3. Меню "Формат"
format_menu = Menu(menu_bar, tearoff=False)
menu_bar.add_cascade(label="Формат", menu=format_menu)
format_menu.add_command(label="Колір тексту", command=change_text_color)
format_menu.add_command(label="Колір фону", command=change_background_color)

# 4. Меню "Довідка"
help_menu = Menu(menu_bar, tearoff=False)
menu_bar.add_cascade(label="Довідка", menu=help_menu)
help_menu.add_command(label="Про програму", command=show_about)
help_menu.add_command(label="Довідка про діалогові вікна", command=show_help)

# --- Етап 3: контекстне меню ---
context_menu = Menu(root, tearoff=0)
context_menu.add_command(label="Колір тексту", command=change_text_color)
context_menu.add_command(label="Колір фону", command=change_background_color)
context_menu.add_command(label="Зберегти", command=save_file)


def show_context_menu(event):
    context_menu.post(event.x_root, event.y_root)


text_area.bind("<Button-3>", show_context_menu)

root.mainloop()
