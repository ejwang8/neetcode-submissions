# another unintuitive problem - this is a design problem - study solution for put/get

class Node:

    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        return

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # hashmap for constant look up. cache[key] = Node

        # initialize a doubly linked list!
        # 2 dummy nodes for left/LRU and right/MRU
            # use case - remove form left/LRU, insert at right/MRU
        self.lru, self.mru = Node(0, 0), Node(0, 0)
        self.lru.next = self.mru
        self.mru.prev = self.lru
        return

    def get(self, key: int) -> int:
        # print('get', key)
        # if key exists, return val corresponding. also remove node and insert at right/MRU
            # only edit doubly linked list, not hashmap
        # if does not exist, return -1
        if key in self.cache:
            val = self.cache[key].val
            # REMOVE NODE AT self.cache[key]
            self.remove(self.cache[key])
            # INSERT NODE at self.cache[key] # works bc hashmap not touched, just list moved around
            self.insert(self.cache[key])
            return val
        return -1

    def remove(self, node: Node) -> None:
        # print('remove', node)
        node.prev.next = node.next
        node.next.prev = node.prev
        return
    
    def insert(self, node: Node) -> None: # inserting onto right/MRU
        # print('insert', node)
        node.prev, node.next = self.mru.prev, self.mru
        self.mru.prev.next = node
        self.mru.prev = node
        return

    def put(self, key: int, value: int) -> None:
        # print('put', key, value)
        # if key exists, update value and remove node / insert at right/MRU
            # edit both hash map & doubly linked list
        # also consider if len(cache) > capacity -- in taht case we just wanna delete LRU after
        if key in self.cache:
            # REMOVE NODE at self.cache[key]
            self.remove(self.cache[key])
        # update hashmap to point to new Node
        self.cache[key] = Node(key, value)
        # INSERT NODE at self.cache[key]
        self.insert(self.cache[key])
        
        if len(self.cache) > self.capacity:
            # delete LRU: remove LRU node, delete key from hashmap
            lru_node = self.lru.next # right of dummy
            # self.cache.pop(lru.key)
            self.remove(lru_node)
            del self.cache[lru_node.key]
        return
