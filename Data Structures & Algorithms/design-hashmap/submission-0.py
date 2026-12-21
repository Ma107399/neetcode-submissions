class ListNode:
      def __init__(self, key=-1, value=-1, next=None):
        self.key=key
        self.value=value
        self.next=next

class MyHashMap:

    def __init__(self):
        self.map=[ListNode() for _ in range(1000)]
        
    def hashIt(self, key):
        return key % len(self.map)

    def put(self, key: int, value: int) -> None:
        currentNode= self.map[self.hashIt(key)]
        while currentNode.next:
            if currentNode.next.key== key:  #key already exists in the LinkedList
                currentNode.next.value= value
                return
            currentNode= currentNode.next
        currentNode.next= ListNode(key, value)

    def get(self, key: int) -> int:
        currentNode= self.map[self.hashIt(key)].next
        while currentNode:
            if currentNode.key == key:
                return currentNode.value
            currentNode=currentNode.next
        return -1
        

    def remove(self, key: int) -> None:
        currentNode= self.map[self.hashIt(key)]
        while currentNode and currentNode.next:
            if currentNode.next.key== key:
                currentNode.next=currentNode.next.next
                return
            currentNode=currentNode.next


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)