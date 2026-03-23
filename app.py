import config
from db.app_db import init_db 
from db.queries import add_task, get_tasks
from db.delete_task import delete_task

DB_NAME = "tasks.db"



def main():
    init_db(config.db_name)
    add_task(config.db_name, "Сделать ДЗ")

    tasks = get_tasks(config.db_name)
    for task in tasks:
        print(task)

    task_id_to_delete = int(input("\nВведите ID задачи для удаления: "))
    delete_task(config.db_name, task_id_to_delete)

    print("\nСписок задач после удаления:")
    tasks = get_tasks(config.db_name)
    for task in tasks:
        print(task)
   
      
if __name__ == "__main__":
    main()