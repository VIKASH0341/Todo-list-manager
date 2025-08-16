import json
import os
from datetime import datetime

class TodoList:
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from file if it exists"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_tasks(self):
        """Save tasks to file"""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)
    
    def add_task(self, description):
        """Add a new task"""
        task = {
            "id": len(self.tasks) + 1,
            "description": description,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"✅ Task added: '{description}'")
    
    def view_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            print("📝 No tasks found!")
            return
        
        print("\n📋 YOUR TO-DO LIST:")
        print("-" * 50)
        
        for i, task in enumerate(self.tasks, 1):
            status = "✓" if task["completed"] else "○"
            description = task["description"]
            created = task["created_at"]
            
            print(f"{i}. [{status}] {description}")
            print(f"   Created: {created}")
            
            if task["completed"]:
                print("   Status: COMPLETED ✨")
            else:
                print("   Status: PENDING ⏳")
            print()
    
    def mark_complete(self, task_number):
        """Mark a task as complete"""
        if 1 <= task_number <= len(self.tasks):
            task = self.tasks[task_number - 1]
            if task["completed"]:
                print(f"⚠️  Task '{task['description']}' is already completed!")
            else:
                task["completed"] = True
                self.save_tasks()
                print(f"🎉 Task completed: '{task['description']}'")
        else:
            print("❌ Invalid task number!")
    
    def delete_task(self, task_number):
        """Delete a task"""
        if 1 <= task_number <= len(self.tasks):
            task = self.tasks.pop(task_number - 1)
            # Update IDs for remaining tasks
            for i, remaining_task in enumerate(self.tasks):
                remaining_task["id"] = i + 1
            self.save_tasks()
            print(f"🗑️  Task deleted: '{task['description']}'")
        else:
            print("❌ Invalid task number!")
    
    def clear_completed(self):
        """Remove all completed tasks"""
        initial_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if not task["completed"]]
        
        # Update IDs
        for i, task in enumerate(self.tasks):
            task["id"] = i + 1
        
        removed_count = initial_count - len(self.tasks)
        self.save_tasks()
        print(f"🧹 Removed {removed_count} completed task(s)")

def show_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("🎯 TO-DO LIST MANAGER")
    print("="*50)
    print("1. View all tasks")
    print("2. Add new task")
    print("3. Mark task as complete")
    print("4. Delete task")
    print("5. Clear completed tasks")
    print("6. Exit")
    print("-" * 50)

def get_user_choice():
    """Get user input for menu choice"""
    try:
        choice = int(input("Enter your choice (1-6): "))
        return choice
    except ValueError:
        print("❌ Please enter a valid number!")
        return None

def main():
    """Main program loop"""
    todo = TodoList()
    
    print("🎉 Welcome to your To-Do List Manager!")
    
    while True:
        show_menu()
        choice = get_user_choice()
        
        if choice == 1:
            todo.view_tasks()
        
        elif choice == 2:
            description = input("\n📝 Enter task description: ").strip()
            if description:
                todo.add_task(description)
            else:
                print("❌ Task description cannot be empty!")
        
        elif choice == 3:
            todo.view_tasks()
            if todo.tasks:
                try:
                    task_num = int(input("\n✅ Enter task number to complete: "))
                    todo.mark_complete(task_num)
                except ValueError:
                    print("❌ Please enter a valid task number!")
        
        elif choice == 4:
            todo.view_tasks()
            if todo.tasks:
                try:
                    task_num = int(input("\n🗑️  Enter task number to delete: "))
                    todo.delete_task(task_num)
                except ValueError:
                    print("❌ Please enter a valid task number!")
        
        elif choice == 5:
            todo.clear_completed()
        
        elif choice == 6:
            print("\n👋 Thanks for using To-Do List Manager! Goodbye!")
            break
        
        else:
            print("❌ Invalid choice! Please select 1-6.")
        
        # Pause before showing menu again
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()