class Patient:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency

    def __lt__(self, other):
        return self.urgency < other.urgency

    def __repr__(self):
        return f"{self.name} (Urgency: {self.urgency})"


class MinHeap:
    def __init__(self):
        self.data = []

    def insert(self, patient):
        self.data.append(patient)
        self._heapify_up(len(self.data) - 1)

    def remove_min(self):
        if not self.data:
            return None
        if len(self.data) == 1:
            return self.data.pop()
        root = self.data[0]
        self.data[0] = self.data.pop()
        self._heapify_down(0)
        return root

    def peek(self):
        return self.data[0] if self.data else None

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.data[index] < self.data[parent]:
            self.data[index], self.data[parent] = self.data[parent], self.data[index]
            self._heapify_up(parent)

    def _heapify_down(self, index):
        left = 2 * index + 1
        right = 2 * index + 2
        smallest = index
        if left < len(self.data) and self.data[left] < self.data[smallest]:
            smallest = left
        if right < len(self.data) and self.data[right] < self.data[smallest]:
            smallest = right
        if smallest != index:
            self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
            self._heapify_down(smallest)

    def print_heap(self):
        for p in self.data:
            print(p)


if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("John", 5))
    heap.insert(Patient("Alice", 2))
    heap.insert(Patient("Bob", 7))
    heap.insert(Patient("Eva", 1))
    heap.print_heap()
    print("Most urgent:", heap.peek())
    print("Removed:", heap.remove_min())
    print("After removal:")
    heap.print_heap()
