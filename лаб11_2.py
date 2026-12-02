from tkinter import *
from tkinter.messagebox import showinfo, showwarning, showerror
import random

arr = []  # Список для зберігання елементів масиву


def fill_array():
    global arr
    arr.clear()
    listbox_orig.delete(0, END)
    listbox_sort.delete(0, END)
    lbl_result.config(text="Результат = ")
    try:
        n = int(entry_n.get())
        if n <= 0:
            showerror("Помилка", "Кількість елементів має бути більшою за 0!")
            return
        for _ in range(n):
            num = random.randint(-20, 20)
            arr.append(num)
            listbox_orig.insert(END, num)
    except ValueError:
        showerror("Помилка", "Введіть ціле додатне число!")


def sort_array():
    if not arr:
        showwarning("Увага", "Спочатку заповніть масив!")
        return
    a = arr.copy()

    # Варіант 4: за зростанням, метод екстремальних елементів (вибором)
    for i in range(len(a) - 1):
        idx = i
        for j in range(i + 1, len(a)):
            if a[j] < a[idx]:
                idx = j
        a[i], a[idx] = a[idx], a[i]

    listbox_sort.delete(0, END)
    for item in a:
        listbox_sort.insert(END, item)


def calculate_task():
    if not arr:
        showwarning("Увага", "Спочатку заповніть масив!")
        return

    # Варіант 4: замінити всі від'ємні елементи їх номерами (індексами)
    new_arr = []
    for i in range(len(arr)):
        if arr[i] < 0:
            new_arr.append(i)
        else:
            new_arr.append(arr[i])
    lbl_result.config(text="Результат = " + str(new_arr))


# --- ЗМІНА ТЕМИ ОФОРМЛЕННЯ ---
def set_theme(bg_win, fg_text, bg_list):
    root.config(bg=bg_win)
    for lbl in (lbl_orig, lbl_sort, lbl_count, lbl_result):
        lbl.config(bg=bg_win, fg=fg_text)
    for lb in (listbox_orig, listbox_sort):
        lb.config(bg=bg_list, fg=fg_text)


def show_popup(event):
    popup_menu.post(event.x_root, event.y_root)


# --- ВІКНО ТА МЕНЮ ---
root = Tk()
root.title("Масиви")
root.geometry("640x340")
root.resizable(False, False)

main_menu = Menu(root)
root.config(menu=main_menu)

actions_menu = Menu(main_menu, tearoff=0)
main_menu.add_cascade(label="Дії з масивом", menu=actions_menu)
actions_menu.add_command(label="Заповнити", command=fill_array)
actions_menu.add_command(label="Сортувати", command=sort_array)
actions_menu.add_command(label="Обчислити", command=calculate_task)

about_menu = Menu(main_menu, tearoff=0)
main_menu.add_cascade(label="Про програму", menu=about_menu)
about_menu.add_command(label="Про автора", command=lambda: showinfo(
    "Про автора", "Виконала: Сулима Маргаріта Андріївна, група 2М"))
about_menu.add_command(label="Умова задачі", command=lambda: showinfo(
    "Умова задачі",
    "Варіант 4. Замінити всі від'ємні елементи масиву їх номерами "
    "(індексами) та вивести оновлений список.\n"
    "Сортування: за зростанням, метод екстремальних елементів."))

# Контекстне меню (права кнопка миші)
popup_menu = Menu(root, tearoff=0)
popup_menu.add_command(label="Світлий",
                       command=lambda: set_theme("#FFFFFF", "#000000", "#F8F9FA"))
popup_menu.add_command(label="Темний",
                       command=lambda: set_theme("#2B2B2B", "#FFFFFF", "#3C3F41"))
popup_menu.add_command(label="Відновити початкові кольори",
                       command=lambda: set_theme("SystemButtonFace", "black", "white"))
root.bind("<Button-3>", show_popup)

# --- РОЗМІЩЕННЯ ЕЛЕМЕНТІВ ---
lbl_orig = Label(root, text="Вихідний масив")
lbl_orig.grid(row=0, column=0, padx=15, pady=8)
lbl_sort = Label(root, text="Посортований масив")
lbl_sort.grid(row=0, column=1, padx=15, pady=8)
lbl_count = Label(root, text="Кількість елементів масиву:")
lbl_count.grid(row=0, column=2, padx=15, pady=8)

listbox_orig = Listbox(root, width=18, height=12)
listbox_orig.grid(row=1, column=0, rowspan=5, padx=15)
listbox_sort = Listbox(root, width=18, height=12)
listbox_sort.grid(row=1, column=1, rowspan=5, padx=15)

entry_n = Entry(root, width=22)
entry_n.grid(row=1, column=2, pady=4)

Button(root, text="Заповнити", width=18, command=fill_array).grid(row=2, column=2, pady=3)
Button(root, text="Сортувати", width=18, command=sort_array).grid(row=3, column=2, pady=3)
Button(root, text="Обчислити", width=18, command=calculate_task).grid(row=4, column=2, pady=3)

lbl_result = Label(root, text="Результат = ", font=("Times New Roman", 10, "bold"),
                   wraplength=190, justify=LEFT)
lbl_result.grid(row=5, column=2, pady=10)

root.mainloop()
