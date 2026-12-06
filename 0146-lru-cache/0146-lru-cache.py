class Node:
    def __init__(self,key,val):
        self.key=key
        self.val=val
        self.prev=None
        self.next=None






class LRUCache:
    def __init__(self, capacity: int):
        self.capacity =capacity 
        self.cache={}

        self.head=Node(0,0)
        self.tail=Node(0,0)

        self.head.next=self.tail
        self.tail.prev=self.head




    

        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node=self.cache[key] 
        prev=node.prev
        nex=node.next
        prev.next=nex
        nex.prev=prev

        last=self.tail.prev
        last.next=node
        node.prev=last
        node.next=self.tail
        self.tail.prev=node

        return node.val







        

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            node=Node(key,value)

            self.cache[key]=node
             
            last=self.tail.prev
            last.next=node
            node.prev=last
            node.next=self.tail
            self.tail.prev=node

        else:
            node=self.cache[key]
            node.val=value

            prev=node.prev
            nex=node.next
            prev.next=nex
            nex.prev=prev

            last=self.tail.prev
            last.next=node
            node.prev=last
            node.next=self.tail
            self.tail.prev=node

        if len(self.cache)>self.capacity:
            node=self.head.next

            prev=node.prev
            nex=node.next
            prev.next=nex
            nex.prev=prev

            del self.cache[node.key]




             


        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)