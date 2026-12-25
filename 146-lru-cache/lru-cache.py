class Node():
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dict = {}
        self.head = Node(0,0)
        self.tail = Node(0,0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node: Node):
        node.prev.next = node.next
        node.next.prev = node.prev

        self.dict.pop(node.key, None)

    def add(self, node: Node):
        self.tail.prev.next = node
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev = node

        self.dict[node.key] = node

    def get(self, key: int) -> int:
        if key not in self.dict:
            return -1

        node = self.dict[key]

        self.remove(node)
        self.add(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        new_node = Node(key, value)

        if key in self.dict:
            self.remove(self.dict[key])
            self.add(new_node)
        else:
            if len(self.dict) >= self.capacity:
                self.remove(self.head.next)

            self.add(new_node)
        

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)