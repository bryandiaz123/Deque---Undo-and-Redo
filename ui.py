import tkinter as tk
from tkinter import messagebox
from action_manager import ActionManager

class UndoRedoUI:
    def __init__(self, root):
        self.manager = ActionManager()

        self.root = root
        self.root.title("Sistema Undo/Redo")

        self.label = tk.Label(root, text="Ingrese una acción")
        self.label.pack()

        self.entry = tk.Entry(root, width=40)
        self.entry.pack()

        self.add_button = tk.Button(
            root,
            text="Agregar Acción",
            command=self.add_action
        )
        self.add_button.pack()

        self.undo_button = tk.Button(
            root,
            text="Undo",
            command=self.undo_action
        )
        self.undo_button.pack()

        self.redo_button = tk.Button(
            root,
            text="Redo",
            command=self.redo_action
        )
        self.redo_button.pack()

        self.history_label = tk.Label(root, text="Historial:")
        self.history_label.pack()

        self.history_box = tk.Text(root, height=10, width=50)
        self.history_box.pack()

        self.state_label = tk.Label(root, text="Estado actual:")
        self.state_label.pack()

        self.state_box = tk.Label(root, text="")
        self.state_box.pack()

        self.update_display()

    def add_action(self):
        action = self.entry.get()

        try:
            self.manager.add_action(action)
            self.entry.delete(0, tk.END)
            self.update_display()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def undo_action(self):
        try:
            self.manager.undo()
            self.update_display()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def redo_action(self):
        try:
            self.manager.redo()
            self.update_display()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_display(self):
        self.history_box.delete(1.0, tk.END)

        history = self.manager.get_history()

        for item in history:
            self.history_box.insert(tk.END, f"{item}\n")

        current = self.manager.get_current_state()

        self.state_box.config(text=", ".join(current))
