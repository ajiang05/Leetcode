"""
    We have a doubly linked list 
    We shoudl start with a head and tail that is None so edge cases are easier
    We have to create a delete method
    We have to create a insert method

    For get we just use the dictionary
        We delete the position the node was at
        We insert the position at the head

    For put
    if key is there we update
    else:
        If capacity is max:
            We remove the node after tail
            We add it to head
        else:
            We add to head
"""
class Node:
    def __init__(self,key,value):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None
        

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.nodes = {}
        self.head = Node(None,None)
        self.tail = Node(None,None)

        self.head.prev = self.tail
        self.tail.next = self.head
    
    def delete(self,curr_node):
        prev_node = curr_node.prev
        next_node = curr_node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def insert(self,curr_node):
        prev_head = self.head.prev
        prev_head.next = curr_node
        curr_node.next = self.head
        curr_node.prev = prev_head
        self.head.prev = curr_node

    def get(self, key: int) -> int:
        if key in self.nodes:
            self.delete(self.nodes[key])
            self.insert(self.nodes[key])
            return self.nodes[key].val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self.delete(self.nodes[key])
            self.nodes[key] = Node(key,value)
            self.insert(self.nodes[key])
        else:
            if len(self.nodes)==self.cap:
                del self.nodes[self.tail.next.key]
                self.nodes[key] = Node(key,value)
                self.delete(self.tail.next)
                self.insert(self.nodes[key])
            else:
                self.nodes[key] = Node(key,value)
                self.insert(self.nodes[key])




# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)