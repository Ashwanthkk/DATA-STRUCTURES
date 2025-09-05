class Node:
    def __init__(self,val,next=None):
        self.val=val
        self.next=next

class LinkedList:
    
      def __init__(self):
            self.head=None

      def addend(self,data):
            new_node=Node(data)
            if self.head is None:
                  self.head=new_node

            else:
                  current=self.head

                  while current.next:
                        current=current.next

                  current.next=new_node
     
      def addbegin(self,data):
            new_node=Node(data)
            new_node.next=self.head
            self.head=new_node

      def addindex(self,data,index):

            new_node=Node(data)

            if index==0:
                  new_node.next=self.head
                  self.head=new_node
                  return 
          
            current=self.head
            pos=0

            while current and pos<index-1:
                  current=current.next
                  pos+=1
            
            new_node.next=current.next
            current.next=new_node

      def delete(self,index):
            if self.head is None:
                  return
            if index==0:

                  self.head=self.head.next

                  return 
            
            current=self.head
            pos=0

            while current and pos < index - 1:
                  current=current.next
                  pos+=1

            if current is None or current.next is None:
                  return
            current.next=current.next.next


      def traverse(self):
            current=self.head
            link=[]
                  
            while current:
                  link.append(current.val)
                  current=current.next
            return ' -> '.join(map(str,link))
      
ll=LinkedList()
ll.addend(10)
ll.addend(29)
ll.addend(30)
ll.addindex(80,2)
ll.delete(3)
ll.addbegin(100)
ll.addend(40)
ll.addend(50)
ll.addend(60)

result=ll.traverse()
print(result)
