from deque_custom import Deque
from action_manager import ActionManager

dq = Deque()

assert dq.is_empty() == True

dq.add_rear("A")
dq.add_front("B")

assert dq.size() == 2

assert dq.remove_front() == "B"
assert dq.remove_rear() == "A"

manager = ActionManager()

manager.add_action("Escribir Hola")
manager.add_action("Agregar Mundo")

assert manager.get_current_state() == [
    "Escribir Hola",
    "Agregar Mundo"
]

manager.undo()

assert manager.get_current_state() == [
    "Escribir Hola"
]

manager.redo()

assert manager.get_current_state() == [
    "Escribir Hola",
    "Agregar Mundo"
]

print("Todas las pruebas pasaron correctamente")
