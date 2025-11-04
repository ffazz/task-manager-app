import os
import json
from datetime import datetime

class TaskManager:
    def __init__(self):
        self.tasks_file = "tasks.json"
        self.tasks = self.load_tasks()
    def show_statistics(self):
        """Tampilkan statistik task"""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t['completed'])
        pending = total - completed
        print(f"\n STATISTIK")
        print(f"Total Task: {total}")
        print(f"Selesai: {completed}")
        print(f"Pending: {pending}")
    def load_tasks(self):
        """Load tasks dari file JSON"""
        if os.path.exists(self.tasks_file):
            try:
                with open(self.tasks_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_tasks(self):
        """Simpan tasks ke file JSON"""
        with open(self.tasks_file, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, indent=2, ensure_ascii=False)

    def add_task(self, title, description=""):
        """Tambah task baru"""
        task = {
            'id': len(self.tasks) + 1,
            'title': title,
            'description': description,
            'completed': False,
            'created_at': datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.save_tasks()
        return task

    def list_tasks(self):
        """Tampilkan semua tasks"""
        if not self.tasks:
            print("\n📝 Tidak ada task!")
            return

        print("\n" + "="*60)
        print("DAFTAR TASK")
        print("="*60)
        for task in self.tasks:
            status = "✓" if task['completed'] else "○"
            print(f"{status} [{task['id']}] {task['title']}")
            if task['description']:
                print(f"   Deskripsi: {task['description']}")
            print(f"   Dibuat: {task['created_at'][:19]}")
            print("-"*60)

    def complete_task(self, task_id):
        """Tandai task sebagai selesai"""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                self.save_tasks()
                return True
        return False

    def delete_task(self, task_id):
        """Hapus task"""
        self.tasks = [t for t in self.tasks if t['id'] != task_id]
        # Re-index
        for i, task in enumerate(self.tasks, 1):
            task['id'] = i
        self.save_tasks()
        

    def show_menu(self):
        """Tampilkan menu"""
        print("\n" + "="*60)
        print("SIMPLE TASK MANAGER")
        print("="*60)
        print("1. Tambah Task")
        print("2. Lihat Task")
        print("3. Selesaikan Task")
        print("4. Hapus Task")
        print("5. Keluar")
        print("6. Statistik")
        print("="*60)

    def run(self):
        """Jalankan aplikasi"""
        print("\n🚀 Task Manager - Cross Platform CLI Application")
        print("Platform: Linux/Windows Compatible\n")

        while True:
            self.show_menu()
            choice = input("\nPilih menu (1-6): ").strip()

            if choice == '1':
                title = input("Judul task: ").strip()
                desc = input("Deskripsi (opsional): ").strip()
                if title:
                    self.add_task(title, desc)
                    print("\n✓ Task berhasil ditambahkan!")
                else:
                    print("\n✗ Judul tidak boleh kosong!")

            elif choice == '2':
                self.list_tasks()


            elif choice == '6':
                # Tampilkan statistik task
                self.show_statistics()

            elif choice == '3':
                self.list_tasks()
                try:
                    task_id = int(input("\nID task yang selesai: "))
                    if self.complete_task(task_id):
                        print("\n✓ Task ditandai selesai!")
                    else:
                        print("\n✗ Task tidak ditemukan!")
                except ValueError:
                    print("\n✗ ID harus berupa angka!")

            elif choice == '4':
                self.list_tasks()
                try:
                    task_id = int(input("\nID task yang dihapus: "))
                    self.delete_task(task_id)
                    print("\n✓ Task berhasil dihapus!")
                except ValueError:
                    print("\n✗ ID harus berupa angka!")

            elif choice == '5':
                print("\n👋 Terima kasih telah menggunakan Task Manager!")
                break

            else:
                print("\n✗ Pilihan tidak valid!")

            input("\nTekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    app = TaskManager()
    app.run()