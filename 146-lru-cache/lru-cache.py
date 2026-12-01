class _Node:
    def __init__(self, key: int = 0, val: int = 0) -> None:
        self.key = key
        self.val = val
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.cache: dict[int, _Node] = {}

        self.head = _Node()
        self.tail = _Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: _Node) -> None:
        prev_node = node.prev
        next_node = node.next
        if prev_node is not None and next_node is not None:
            prev_node.next = next_node
            next_node.prev = prev_node

    def _add_to_front(self, node: _Node) -> None:
        first_node = self.head.next
        node.prev = self.head
        node.next = first_node
        self.head.next = node
        if first_node is not None:
            first_node.prev = node

    def _move_to_front(self, node: _Node) -> None:
        self._remove(node)
        self._add_to_front(node)

    def _pop_tail(self) -> _Node | None:
        lru_node = self.tail.prev
        if lru_node is None or lru_node is self.head:
            return None
        self._remove(lru_node)
        return lru_node

    def get(self, key: int) -> int:
        node = self.cache.get(key)
        if node is None:
            return -1
        self._move_to_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        node = self.cache.get(key)
        if node is not None:
            node.val = value
            self._move_to_front(node)
            return

        new_node = _Node(key, value)
        self.cache[key] = new_node
        self._add_to_front(new_node)

        if len(self.cache) > self.capacity:
            evicted = self._pop_tail()
            if evicted is not None:
                del self.cache[evicted.key]