class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, motor):
        self.heap.append(motor)
        self._heapify_up(len(self.heap) - 1)

    def extract_max(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        max_motor = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        return max_motor

    def delete_by_plat(self, plat):
        index = -1
        for i, motor in enumerate(self.heap):
            if motor.plat == plat:
                index = i
                break

        if index == -1:
            return False

        self.heap[index] = self.heap[-1]
        self.heap.pop()

        if index < len(self.heap):
            self._heapify_down(index)
            self._heapify_up(index)

        return True

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index].tingkat > self.heap[parent].tingkat:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._heapify_up(parent)

    def _heapify_down(self, index):
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.heap[left].tingkat > self.heap[largest].tingkat:
            largest = left
        if right < len(self.heap) and self.heap[right].tingkat > self.heap[largest].tingkat:
            largest = right

        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self._heapify_down(largest)

    def get_all(self):
        return self.heap