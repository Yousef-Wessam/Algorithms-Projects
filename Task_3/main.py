class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, task):
        self.heap.append(task)
        self._sift_up(len(self.heap) - 1)

    def extract_max(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        highest = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return highest

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[parent]["priority"] >= self.heap[i]["priority"]:
                break
            self.heap[parent], self.heap[i] = self.heap[i], self.heap[parent]
            i = parent

    def _sift_down(self, i):
        n = len(self.heap)
        while True:
            left, right = 2*i + 1, 2*i + 2
            largest = i
            if left < n and self.heap[left]["priority"] > self.heap[largest]["priority"]:
                largest = left
            if right < n and self.heap[right]["priority"] > self.heap[largest]["priority"]:
                largest = right
            if largest == i:
                break
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            i = largest

    def display(self):
        if not self.heap:
            print("No pending tasks.")
        else:
            for task in self.heap:
                print(f'{task["name"]} | priority: {task["priority"]}')


def main():
    scheduler = MaxHeap()
    scheduler.insert({"name": "Submit assignment", "priority": 8})
    scheduler.insert({"name": "Reply to email", "priority": 3})
    scheduler.insert({"name": "Prepare presentation", "priority": 6})

    while True:
        print("\n===== TASK SCHEDULER =====")
        print("1. Insert task")
        print("2. Run highest-priority task (EXTRACT-MAX)")
        print("3. Display pending tasks")
        print("4. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            name = input("Task name: ").strip()
            try:
                priority = int(input("Priority (higher = more important): "))
                if not name:
                    print("Task name cannot be empty.")
                else:
                    scheduler.insert({"name": name, "priority": priority})
                    print("Task added.")
            except ValueError:
                print("Priority must be a whole number.")
        elif choice == "2":
            task = scheduler.extract_max()
            if task is None:
                print("No tasks to run.")
            else:
                print(f'Running: {task["name"]} (priority {task["priority"]})')
        elif choice == "3":
            scheduler.display()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
