# Introduction to Linked List
# From Chapter14 of A Common-sense Guide to Data Structure and Algorithms
# Linked List is a basic Node based data structure
# Implement Classis: Node, Linked List, Doubly Linked List and how to operate them

class Node:
    def __init__(self, value: str, prev_node: None, next_node: None):
        # error: __init__(self, value: str, prev_node: Node, next_node: Node): NameError: name 'Node' is not defined
        self.value = value
        self.prev = prev_node # a reference to another node
        self.next = next_node # a reference to another node

class LinkedList:
    def __init__(self, first_node: Node):
        self.first_node = first_node

    def search_by_node_value(self, target: str):
        if not target: 
            return None

        current_node = self.first_node
        current_node_index = 0
        while current_node:
            if current_node.value == target:
                return current_node_index
            else:
                current_node = current_node.next
                current_node_index += 1
        return None

    def insert_at_first(self, new_node: Node):
        if new_node:
            self.first_node.prev = new_node
            new_node.next = self.first_node
            self.first_node = new_node
        else:
            raise TypeError

    def delete_first_node(self):
        second_node = self.first_node.next
        self.first_node = second_node

    def print_all_elements(self):
        current_node = self.first_node
        while current_node:
            print(current_node.value)
            current_node = current_node.next

    def return_last_node(self):
        current_node = self.first_node
        current_index = 0
        while current_node:
            if current_node.next is None:
                print(current_index)
                return current_node
            current_node = current_node.next
            current_index+=1


    # before: n1 -> n2 -> n3 -> n4
    # after:  n4 -> n3 -> n2 -> n1
    def reverse_linked_list(self):
        current_node = self.first_node # n1
        # 2 pointers swap
        while current_node:
            prev_node = current_node.prev # point to None
            next_node = current_node.next # point to n2

            # change the reference of the current node
            current_node.prev = next_node # n2
            current_node.next = prev_node # None, when a node.next is None, means it's the last node in the linked list
            # at this point, current_node value is Alice, next node is None, previous_node is n2
            # because we are only changing the reference/pointers of the prev and next of the current_node (n1)
            # n2 hasn't changed at all, still have next node is n3, previous_node is n1
            if next_node:
                current_node = next_node 
            else:
                self.first_node = current_node
                return self
                



# object test
n1 = Node(value="Alice", prev_node=None, next_node=None)
n2 = Node(value="Bob", prev_node=None, next_node=None)
n3 = Node(value="Peter", prev_node=None, next_node=None)
n1.prev = None
n1.next = n2
n2.prev = n1
n2.next = n3
n3.prev = n2
n3.next = None
# test 1: n1 successfuly defined
print(n1.next.value)
# test 2: ll1 successfully defined
ll1 = LinkedList(first_node=n1)
print(ll1.search_by_node_value(target="Peter"))
print(ll1.search_by_node_value(target="John"))
# test 3: ll1 insert at first
n4 = Node(value="Dana", prev_node=None, next_node=None)
print(ll1.first_node.value)
print(ll1.search_by_node_value(ll1.first_node.value))
ll1.insert_at_first(n4)
print("Current First Node is")
print(ll1.first_node.value)
print(ll1.search_by_node_value(ll1.first_node.value))
# test 4: ll1 delete the first
# ll1.delete_first_node()
# print("Current First Node is")
# print(ll1.first_node.value)
# print(ll1.search_by_node_value(ll1.first_node.value))
# test 5: print all elements of ll1
print("Normal Sequence of a linked list")
ll1.print_all_elements()
# test 6: return last  element from the list
last_node = ll1.return_last_node()
print(last_node.value)
# test 7: reverse linked list
print("Reverse a linked list")
ll1.reverse_linked_list()
ll1.print_all_elements()

