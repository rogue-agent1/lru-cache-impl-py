#!/usr/bin/env python3
"""LRU Cache — O(1) get/put with doubly-linked list + hash map."""

class Node:
    __slots__=("key","val","prev","next")
    def __init__(self,k=0,v=0): self.key=k;self.val=v;self.prev=self.next=None

class LRUCache:
    def __init__(self, capacity):
        self.cap=capacity;self.map={};self.head=Node();self.tail=Node()
        self.head.next=self.tail;self.tail.prev=self.head
    def _remove(self,node):
        node.prev.next=node.next;node.next.prev=node.prev
    def _add(self,node):
        node.next=self.head.next;node.prev=self.head
        self.head.next.prev=node;self.head.next=node
    def get(self,key):
        if key not in self.map: return -1
        node=self.map[key];self._remove(node);self._add(node)
        return node.val
    def put(self,key,val):
        if key in self.map:
            self._remove(self.map[key]);del self.map[key]
        node=Node(key,val);self._add(node);self.map[key]=node
        if len(self.map)>self.cap:
            lru=self.tail.prev;self._remove(lru);del self.map[lru.key]

def main():
    cache=LRUCache(2);cache.put(1,1);cache.put(2,2)
    print(cache.get(1));cache.put(3,3);print(cache.get(2))

if __name__=="__main__":main()
