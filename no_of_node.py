class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

node1=Node(10)
node2=Node(20)
node3=Node(30)

node1.next=node2
node2.next=node3


c=0
curr=node1
while curr is not None:
    c+=1
    curr=curr.next
print(f"ther are {c} nodes in  linklist")


