class Task:
    def __init__(self, id, title, description, priority, deadline, status,
                 owner, category, estimated_time, notes):
        self.id = id
        self.title = title
        self.description = description
        self.priority = priority
        self.deadline = deadline
        self.status = status
        self.owner = owner
        self.category = category
        self.estimated_time = estimated_time
        self.notes = notes
        self.next = None

class TaskList:
    def __init__(self):
        self.head = None

    def add_task(self, task):
        if self.head is None:
            self.head = task
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = task

    def show_tasks(self):
        current = self.head
        if current is None:
            print(" No hay tareas registradas.")
            return
        print("\n Lista de tareas:")
        while current is not None:
            print(f"""
 ID: {current.id}
 Título: {current.title}
 Descripción: {current.description}
 Prioridad: {current.priority}
 Fecha límite: {current.deadline}
 Estado: {current.status}
 Responsable: {current.owner}
 Categoría: {current.category}
 Tiempo estimado: {current.estimated_time} horas
 Notas: {current.notes}
-----------------------------""")
            current = current.next

    def find_by_id(self, id):
        current = self.head
        while current is not None:
            if current.id == id:
                return current
            current = current.next
        return None

    def filter_by_priority(self, priority):
        current = self.head
        print(f"\n Tareas con prioridad '{priority}':")
        found = False
        while current is not None:
            if current.priority.lower() == priority.lower():
                print(f"- {current.title} (ID: {current.id})")
                found = True
            current = current.next
        if not found:
            print("No se encontraron tareas con esa prioridad.")

    def count_tasks(self):
        current = self.head
        count = 0
        while current is not None:
            count += 1
            current = current.next
        print(f"\n Total de tareas registradas: {count}")

#  Interfaz interactiva
task_list = TaskList()

def create_task():
    print("\n Crear nueva tarea:")
    id = input("ID: ")
    title = input("Título: ")
    description = input("Descripción: ")
    priority = input("Prioridad (alta/media/baja): ")
    deadline = input("Fecha límite (YYYY-MM-DD): ")
    status = input("Estado (pendiente/en progreso/completada): ")
    owner = input("Responsable: ")
    category = input("Categoría (personal/academica/tecnica/etc.): ")
    estimated_time = input("Tiempo estimado (horas): ")
    notes = input("Notas adicionales: ")

    task = Task(id, title, description, priority, deadline, status,
                owner, category, estimated_time, notes)
    task_list.add_task(task)
    print(" Tarea agregada exitosamente.")

while True:
    print("\n Menú principal:")
    print("1. Agregar nueva tarea")
    print("2. Mostrar todas las tareas")
    print("3. Buscar tarea por ID")
    print("4. Filtrar tareas por prioridad")
    print("5. Contar tareas registradas")
    print("6. Salir")

    option = input("Selecciona una opción: ")

    if option == "1":
        create_task()
    elif option == "2":
        task_list.show_tasks()
    elif option == "3":
        id_search = input("Ingrese el ID de la tarea: ")
        task = task_list.find_by_id(id_search)
        if task:
            print(f"\n Tarea encontrada:\nTítulo: {task.title}\nEstado: {task.status}")
        else:
            print(" Tarea no encontrada.")
    elif option == "4":
        priority = input("Prioridad a filtrar (alta/media/baja): ")
        task_list.filter_by_priority(priority)
    elif option == "5":
        task_list.count_tasks()
    elif option == "6":
        print(" Saliendo del sistema.")
        break
    else:
        print(" Opción inválida.")
