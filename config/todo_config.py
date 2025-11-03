
class TodoConfig:
    __db = None
    
    def __init__(self, database):
        self.__db = database
    
    def perform_addTodo(self, todo):
        if not todo:
            return 'Todo can\'t be empty'
        
        self.__db.append(todo)
        return 'Todo added successfully'
    
    def perform_delete(self, index):
        if index > len(self.__db):
            return 'Index out of range'
        elif not isinstance(index, int):
            return 'Index must be a number'
        else:
            self.__db.pop(index)
            return 'Todo deleted successfully'
        
    def get_todos(self):
        return self.__db