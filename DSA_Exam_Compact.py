# DATA STRUCTURE USING PYTHON | 26MCAC102 | 20 PRACTICALS
# RUN OFFLINE (choose one method):
# Jupyter: Open DSA_Exam_Compact.ipynb; select Python 3 and a code cell; Shift+Enter.
# VS Code: Open file folder > Terminal > New Terminal; python DSA_Exam_Compact.py 3
# Notepad: Copy one question from TXT; Save As Q03.py (All files).
# Windows Terminal / PowerShell / CMD: Open saved folder; python Q03.py
# Change 3 / Q03 to your question. If python fails, try py instead.
# Ctrl+F: Q01 to Q20. Enter space-separated integers; N = missing tree child.
# Python 3 required; Jupyter only for notebook. No internet or extra packages.

# ==============================================================================
# **Q01. Write a Python program to perform insertion, deletion, searching and traversal operations on an array.**
# ==============================================================================
def run_q01():  # Run Q01
    from array import array  # Import array
    a = array('i', map(int, input("Enter array elements: ").split()))  # Create integer array
    value = int(input("Enter value to insert: "))  # Input new value
    pos = int(input("Enter insertion index (0-based): "))  # Input index
    if 0 <= pos <= len(a):  # Validate index
        a.insert(pos, value)  # Insert at index
    else:  # Invalid index
        print("Invalid insertion index")  # Print error
    print("After insertion:", a.tolist())  # Show updated array
    value = int(input("Enter value to delete: "))  # Input deletion value
    if value in a:  # Check value exists
        a.remove(value)  # Remove first match
    else:  # Value absent
        print("Value not found")  # Print message
    print("After deletion:", a.tolist())  # Show remaining array
    key = int(input("Enter value to search: "))  # Input search key
    if key in a:  # Check key exists
        print("Found at index:", a.index(key))  # Show first index
    else:  # Key absent
        print("Not found")  # Print message
    print("Traversal:", end=" ")  # Traversal heading
    for item in a:  # Visit each element
        print(item, end=" ")  # Print element
    print()  # New line


# ==============================================================================
# **Q02. Write a Python program to implement Linear Search and Binary Search and compare their results.**
# ==============================================================================
def run_q02():  # Run Q02
    def linear_search(a, key):  # Linear search
        for i in range(len(a)):  # Scan all indexes
            if a[i] == key:  # Compare with key
                return i  # Return found index
        return -1  # Not found

    def binary_search(a, key):  # Binary search
        low, high = 0, len(a) - 1  # Set search bounds
        while low <= high:  # While range exists
            mid = (low + high) // 2  # Find middle index
            if a[mid] == key:  # Key matches
                return mid  # Return index
            elif a[mid] < key:  # Key is larger
                low = mid + 1  # Search right half
            else:  # Key is smaller
                high = mid - 1  # Search left half
        return -1  # Not found

    a = list(map(int, input("Enter elements: ").split()))  # Input list
    a.sort()  # Sort for binary search
    key = int(input("Enter search value: "))  # Input key
    l = linear_search(a, key)  # Run linear search
    b = binary_search(a, key)  # Run binary search
    print("Sorted list:", a)  # Show sorted list
    print("Linear search index:", l)  # Show linear result
    print("Binary search index:", b)  # Show binary result
    print("Both agree on presence:", (l != -1) == (b != -1))  # Compare key presence
    print("Linear: O(n), Binary: O(log n) on sorted data")  # Compare time complexity


# ==============================================================================
# **Q03. Write a Python program to implement Bubble Sort and display the array after each pass.**
# ==============================================================================
def run_q03():  # Run Q03
    a = list(map(int, input("Enter elements: ").split()))  # Input numbers
    n = len(a)  # List length
    for i in range(n - 1):  # Repeat n-1 passes
        for j in range(n - i - 1):  # Compare unsorted pairs
            if a[j] > a[j + 1]:  # Wrong order?
                a[j], a[j + 1] = a[j + 1], a[j]  # Swap neighbors
        print("Pass", i + 1, ":", a)  # Show each pass
    print("Sorted array:", a)  # Show sorted list


# ==============================================================================
# **Q04. Write a Python program to implement Insertion Sort and arrange the given elements in ascending order.**
# ==============================================================================
def run_q04():  # Run Q04
    a = list(map(int, input("Enter elements: ").split()))  # Input numbers
    for i in range(1, len(a)):  # Start at second item
        key = a[i]  # Save current key
        j = i - 1  # Previous index
        while j >= 0 and a[j] > key:  # Find larger elements
            a[j + 1] = a[j]  # Shift item right
            j -= 1  # Move left
        a[j + 1] = key  # Insert key correctly
    print("Sorted array:", a)  # Show sorted list


# ==============================================================================
# **Q05. Write a Python program to create a singly linked list and display all its nodes.**
# ==============================================================================
def run_q05():  # Run Q05
    class Node:  # Singly linked node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.next = None  # No next node

    head = None  # Empty list
    tail = None  # Track tail
    for value in map(int, input("Enter node values: ").split()):  # Read each value
        new = Node(value)  # Create node
        if head is None:  # Empty list?
            head = new  # Set head
        else:  # Nonempty list
            tail.next = new  # Link tail to node
        tail = new  # Update tail
    current = head  # Start at head
    while current is not None:  # Until list ends
        print(current.data, end=" -> ")  # Print node data
        current = current.next  # Move forward
    print("None")  # Mark list end


# ==============================================================================
# **Q06. Write a Python program to insert a new node at the beginning, end and a specified position in a singly linked list.**
# ==============================================================================
def run_q06():  # Run Q06
    class Node:  # Singly linked node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.next = None  # No next node

    def insert_begin(head, value):  # Insert at start
        new = Node(value)  # Create node
        new.next = head  # Link to old head
        return new  # Return new head

    def insert_end(head, value):  # Insert at end
        new = Node(value)  # Create node
        if head is None:  # Empty list?
            return new  # New head
        current = head  # Start at head
        while current.next is not None:  # Find tail
            current = current.next  # Move forward
        current.next = new  # Append new node
        return head  # Return head

    def insert_pos(head, value, pos):  # Insert at 1-based position
        if pos < 1:  # Validate position
            print("Invalid position")  # Print error
            return head  # Keep list unchanged
        if pos == 1:  # First position?
            return insert_begin(head, value)  # Insert at start
        current = head  # Start at head
        for _ in range(pos - 2):  # Find previous node
            if current is None:  # List too short?
                break  # Stop loop
            current = current.next  # Move forward
        if current is None:  # Validate position
            print("Invalid position")  # Print error
            return head  # Keep original list
        new = Node(value)  # Create node
        new.next = current.next  # Link to successor
        current.next = new  # Link predecessor to node
        return head  # Return head

    def display(head):  # Display list
        while head is not None:  # Visit nodes
            print(head.data, end=" -> ")  # Print data
            head = head.next  # Move forward
        print("None")  # Mark list end

    head = None  # Empty list
    for value in map(int, input("Enter initial nodes: ").split()):  # Input values
        head = insert_end(head, value)  # Build list
    head = insert_begin(head, int(input("Value at beginning: ")))  # Insert at start
    display(head)  # Show list
    head = insert_end(head, int(input("Value at end: ")))  # Insert at end
    display(head)  # Show list
    value = int(input("Value at specified position: "))  # Input new value
    pos = int(input("Position (1-based): "))  # Input position
    head = insert_pos(head, value, pos)  # Insert at position
    display(head)  # Show final list


# ==============================================================================
# **Q07. Write a Python program to delete a node from the beginning, end and a specified position in a singly linked list.**
# ==============================================================================
def run_q07():  # Run Q07
    class Node:  # Singly linked node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.next = None  # No next node

    def delete_begin(head):  # Delete first node
        if head is None:  # Empty list?
            print("List is empty")  # Print error
            return None  # Keep empty list
        return head.next  # Second node becomes head

    def delete_end(head):  # Delete last node
        if head is None:  # Empty list?
            print("List is empty")  # Print error
            return None  # Keep empty list
        if head.next is None:  # Single node?
            return None  # Remove only node
        current = head  # Start at head
        while current.next.next is not None:  # Find second-last node
            current = current.next  # Move forward
        current.next = None  # Unlink last node
        return head  # Return head

    def delete_pos(head, pos):  # Delete at 1-based position
        if pos < 1:  # Validate position
            print("Invalid position")  # Print error
            return head  # Keep list unchanged
        if pos == 1:  # First position?
            return delete_begin(head)  # Delete first node
        current = head  # Start at head
        for _ in range(pos - 2):  # Find previous node
            if current is None:  # List ended?
                break  # Stop loop
            current = current.next  # Move forward
        if current is None or current.next is None:  # Target missing?
            print("Invalid position")  # Print error
            return head  # Keep list unchanged
        current.next = current.next.next  # Skip target node
        return head  # Return head

    def display(head):  # Display list
        while head is not None:  # Visit each node
            print(head.data, end=" -> ")  # Print data
            head = head.next  # Move forward
        print("None")  # Mark list end

    head = None  # Empty list
    for value in reversed(list(map(int, input("Enter initial nodes: ").split()))):  # Read values backward
        new = Node(value)  # Create node
        new.next = head  # Link to old head
        head = new  # Preserve input order
    head = delete_begin(head)  # Delete first node
    display(head)  # Show list
    head = delete_end(head)  # Delete last node
    display(head)  # Show list
    pos = int(input("Position to delete (1-based): "))  # Input position
    head = delete_pos(head, pos)  # Delete at position
    display(head)  # Show final list


# ==============================================================================
# **Q08. Write a Python program to reverse a singly linked list.**
# ==============================================================================
def run_q08():  # Run Q08
    class Node:  # Singly linked node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.next = None  # No next node

    def display(head):  # Display list
        while head is not None:  # Visit each node
            print(head.data, end=" -> ")  # Print data
            head = head.next  # Move forward
        print("None")  # Mark list end

    head = None  # Empty list
    for value in reversed(list(map(int, input("Enter nodes: ").split()))):  # Read values backward
        new = Node(value)  # Create node
        new.next = head  # Link to old head
        head = new  # Preserve input order
    print("Original list:")  # Print heading
    display(head)  # Show original list
    prev = None  # No previous node
    current = head  # Start at head
    while current is not None:  # Visit each node
        next_node = current.next  # Save next node
        current.next = prev  # Reverse next link
        prev = current  # Advance previous pointer
        current = next_node  # Advance current pointer
    head = prev  # Set new head
    print("Reversed list:")  # Print heading
    display(head)  # Show reversed list


# ==============================================================================
# **Q09. Write a Python program to create and traverse a doubly linked list.**
# ==============================================================================
def run_q09():  # Run Q09
    class Node:  # Doubly linked node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.prev = None  # No previous node
            self.next = None  # No next node

    head = None  # Empty list
    tail = None  # Track tail
    for value in map(int, input("Enter nodes: ").split()):  # Input values
        new = Node(value)  # Create node
        if head is None:  # Empty list?
            head = new  # Set head
        else:  # Nonempty list
            tail.next = new  # Link tail forward
            new.prev = tail  # Link node backward
        tail = new  # Update tail
    current = head  # Start at head
    print("Forward:", end=" ")  # Forward heading
    while current is not None:  # Traverse forward
        print(current.data, end=" ")  # Print data
        current = current.next  # Next node
    print()  # New line
    current = tail  # Start at tail
    print("Backward:", end=" ")  # Backward heading
    while current is not None:  # Traverse backward
        print(current.data, end=" ")  # Print data
        current = current.prev  # Previous node
    print()  # New line


# ==============================================================================
# **Q10. Write a Python program to perform insertion and deletion operations in a circular linked list.**
# ==============================================================================
def run_q10():  # Run Q10
    class Node:  # Circular linked node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.next = None  # No next node

    def insert_end(tail, value):  # Insert at end
        new = Node(value)  # Create node
        if tail is None:  # Empty circle?
            new.next = new  # Point to itself
        else:  # Nonempty circle
            new.next = tail.next  # Point to head
            tail.next = new  # Link old tail
        return new  # Return new tail

    def delete(tail, value):  # Delete first matching node
        if tail is None:  # Empty circle?
            print("List is empty")  # Print error
            return None  # Keep empty circle
        prev = tail  # Previous starts at tail
        current = tail.next  # Start at head
        while True:  # Traverse circle
            if current.data == value:  # Target found?
                if current.next is current:  # Single node?
                    return None  # Remove only node
                prev.next = current.next  # Skip target node
                if current is tail:  # Deleting tail?
                    tail = prev  # Update tail
                return tail  # Return tail
            prev = current  # Advance previous
            current = current.next  # Advance current
            if current is tail.next:  # Back at head?
                break  # Stop after full circle
        print("Value not found")  # Value absent
        return tail  # Keep original circle

    def display(tail):  # Display circle once
        if tail is None:  # Empty circle?
            print("Empty list")  # Print message
            return  # Exit function
        current = tail.next  # Start at head
        while True:  # Traverse circle
            print(current.data, end=" -> ")  # Print data
            current = current.next  # Next node
            if current is tail.next:  # Back at head?
                break  # Stop full-circle traversal
        print("Head")  # Mark circular link

    tail = None  # Empty circle
    for value in map(int, input("Enter initial nodes: ").split()):  # Input values
        tail = insert_end(tail, value)  # Build circle
    tail = insert_end(tail, int(input("Enter value to insert: ")))  # Insert value
    display(tail)  # Show circle
    tail = delete(tail, int(input("Enter value to delete: ")))  # Delete value
    display(tail)  # Show circle


# ==============================================================================
# **Q11. Write a Python program to implement a stack using a list with push, pop, peek and display operations.**
# ==============================================================================
def run_q11():  # Run Q11
    stack = []  # Empty list stack
    while True:  # Repeat until exit
        print("1.Push  2.Pop  3.Peek  4.Display  5.Exit")  # Show menu
        choice = input("Enter choice: ")  # Input choice
        if choice == "1":  # Push selected
            value = int(input("Enter value: "))  # Input value
            stack.append(value)  # Push onto top
        elif choice == "2":  # Pop selected
            if stack:  # Stack nonempty?
                print("Popped:", stack.pop())  # Remove top
            else:  # Empty stack
                print("Stack underflow")  # Print underflow
        elif choice == "3":  # Peek selected
            if stack:  # Stack nonempty?
                print("Top:", stack[-1])  # View top only
            else:  # Empty stack
                print("Stack is empty")  # Print message
        elif choice == "4":  # Display selected
            print("Top to bottom:", stack[::-1])  # Show top to bottom
        elif choice == "5":  # Exit selected
            break  # Stop loop
        else:  # Invalid choice
            print("Invalid choice")  # Print error


# ==============================================================================
# **Q12. Write a Python program to check whether an expression contains balanced parentheses using a stack.**
# ==============================================================================
def run_q12():  # Run Q12
    def is_balanced(expression):  # Check balanced brackets
        stack = []  # Empty stack
        pairs = {')': '(', ']': '[', '}': '{'}  # Bracket pairs
        for ch in expression:  # Scan expression
            if ch in "([{":  # Opening bracket?
                stack.append(ch)  # Push opening bracket
            elif ch in pairs:  # Closing bracket?
                if not stack or stack.pop() != pairs[ch]:  # Missing or mismatched opener?
                    return False  # Return False
        return not stack  # True if stack empty

    expression = input("Enter expression: ")  # Input expression
    if is_balanced(expression):  # Check balance
        print("Balanced")  # Print balanced
    else:  # Unbalanced expression
        print("Not balanced")  # Print unbalanced


# ==============================================================================
# **Q13. Write a Python program to implement a circular queue with enqueue, dequeue and display operations.**
# ==============================================================================
def run_q13():  # Run Q13
    size = int(input("Enter queue capacity: "))  # Input capacity
    if size <= 0:  # Invalid capacity?
        print("Capacity must be positive")  # Print error
    else:  # Valid capacity
        queue = [None] * size  # Fixed-size list
        front = rear = -1  # Empty queue markers
        while True:  # Repeat until exit
            print("1.Enqueue  2.Dequeue  3.Display  4.Exit")  # Show menu
            choice = input("Enter choice: ")  # Input choice
            if choice == "1":  # Enqueue selected
                if (rear + 1) % size == front:  # Queue full?
                    print("Queue overflow")  # Print overflow
                else:  # Space available
                    value = int(input("Enter value: "))  # Input value
                    if front == -1:  # Queue empty?
                        front = 0  # Initialize front
                    rear = (rear + 1) % size  # Advance rear circularly
                    queue[rear] = value  # Store at rear
            elif choice == "2":  # Dequeue selected
                if front == -1:  # Queue empty?
                    print("Queue underflow")  # Print underflow
                else:  # Queue nonempty
                    print("Deleted:", queue[front])  # Show front value
                    queue[front] = None  # Clear front slot
                    if front == rear:  # Last item removed?
                        front = rear = -1  # Reset both indexes
                    else:  # Items remain
                        front = (front + 1) % size  # Advance front circularly
            elif choice == "3":  # Display selected
                if front == -1:  # Queue empty?
                    print("Queue is empty")  # Print message
                else:  # Queue nonempty
                    i = front  # Start at front
                    items = []  # Collect FIFO values
                    while True:  # Visit active slots
                        items.append(queue[i])  # Append value
                        if i == rear:  # Reached rear?
                            break  # Stop traversal
                        i = (i + 1) % size  # Advance circularly
                    print("Queue:", items)  # Show queue
            elif choice == "4":  # Exit selected
                break  # Stop loop
            else:  # Invalid choice
                print("Invalid choice")  # Print error


# ==============================================================================
# **Q14. Write a Python program to implement a priority queue and perform insertion and deletion operations.**
# ==============================================================================
def run_q14():  # Run Q14
    import heapq  # Import min-heap
    pq = []  # Empty priority queue
    order = 0  # Tie-break by arrival
    while True:  # Repeat until exit
        print("1.Insert  2.Delete  3.Display  4.Exit")  # Show menu
        choice = input("Enter choice: ")  # Input choice
        if choice == "1":  # Insert selected
            value = input("Enter value: ")  # Input item
            priority = int(input("Enter priority (smaller = higher): "))  # Input priority
            heapq.heappush(pq, (priority, order, value))  # Push to heap
            order += 1  # Advance arrival counter
        elif choice == "2":  # Delete selected
            if pq:  # Queue nonempty?
                p, _, value = heapq.heappop(pq)  # Pop lowest priority number
                print("Deleted:", value, "Priority:", p)  # Show removed item
            else:  # Queue empty
                print("Queue is empty")  # Print error
        elif choice == "3":  # Display selected
            print("Queue:", [(v, p) for p, _, v in sorted(pq)])  # Show priority order
        elif choice == "4":  # Exit selected
            break  # Stop loop
        else:  # Invalid choice
            print("Invalid choice")  # Print error


# ==============================================================================
# **Q15. Write a Python program to create a binary tree and display its preorder, inorder and postorder traversals.**
# ==============================================================================
def run_q15():  # Run Q15
    from collections import deque  # Import deque

    class Node:  # Binary tree node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.left = None  # No left child
            self.right = None  # No right child

    def build_tree():  # Build level-order tree
        values = input("Enter level-order values (N for missing child): ").split()  # Input tree values
        if not values:  # Empty input?
            return None  # Return empty tree
        if values[0].upper() == "N":  # Missing root?
            if any(v.upper() != "N" for v in values[1:]):  # Orphan nodes?
                raise ValueError("Invalid level-order input")  # Reject orphan nodes
            return None  # Return empty tree
        root = Node(int(values[0]))  # Create root
        queue = deque([root])  # Queue pending parents
        i = 1  # Skip root token
        while queue and i < len(values):  # While parents and values remain
            node = queue.popleft()  # Dequeue parent
            if values[i].upper() != "N":  # Left child exists?
                node.left = Node(int(values[i]))  # Create left child
                queue.append(node.left)  # Enqueue left child
            i += 1  # Next input token
            if i < len(values):  # Right token available?
                if values[i].upper() != "N":  # Right child exists?
                    node.right = Node(int(values[i]))  # Create right child
                    queue.append(node.right)  # Enqueue right child
                i += 1  # Next input token
        if any(v.upper() != "N" for v in values[i:]):  # Extra orphan nodes?
            raise ValueError("Invalid level-order input: extra values")  # Reject invalid tree
        return root  # Return root

    def preorder(root):  # Root, Left, Right
        if root is not None:  # Node exists?
            print(root.data, end=" ")  # Visit root
            preorder(root.left)  # Traverse left
            preorder(root.right)  # Traverse right

    def inorder(root):  # Left, Root, Right
        if root is not None:  # Node exists?
            inorder(root.left)  # Traverse left
            print(root.data, end=" ")  # Visit root
            inorder(root.right)  # Traverse right

    def postorder(root):  # Left, Right, Root
        if root is not None:  # Node exists?
            postorder(root.left)  # Traverse left
            postorder(root.right)  # Traverse right
            print(root.data, end=" ")  # Visit root

    try:  # Try tree operations
        root = build_tree()  # Build input tree
        print("Preorder:", end=" ")  # Preorder heading
        preorder(root)  # Run preorder
        print()  # New line
        print("Inorder:", end=" ")  # Inorder heading
        inorder(root)  # Run inorder
        print()  # New line
        print("Postorder:", end=" ")  # Postorder heading
        postorder(root)  # Run postorder
        print()  # New line
    except ValueError:  # Catch invalid input
        print("Invalid level-order input")  # Print error


# ==============================================================================
# **Q16. Write a Python program to perform level-order traversal of a binary tree.**
# ==============================================================================
def run_q16():  # Run Q16
    from collections import deque  # Import deque

    class Node:  # Binary tree node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.left = None  # No left child
            self.right = None  # No right child

    def build_tree():  # Build level-order tree
        values = input("Enter level-order values (N for missing child): ").split()  # Input tree values
        if not values:  # Empty input?
            return None  # Return empty tree
        if values[0].upper() == "N":  # Missing root?
            if any(v.upper() != "N" for v in values[1:]):  # Orphan nodes?
                raise ValueError("Invalid level-order input")  # Reject orphan nodes
            return None  # Return empty tree
        root = Node(int(values[0]))  # Create root
        queue = deque([root])  # Queue pending parents
        i = 1  # Skip root token
        while queue and i < len(values):  # While parents and values remain
            node = queue.popleft()  # Dequeue parent
            if values[i].upper() != "N":  # Left child exists?
                node.left = Node(int(values[i]))  # Create left child
                queue.append(node.left)  # Enqueue left child
            i += 1  # Next input token
            if i < len(values):  # Right token available?
                if values[i].upper() != "N":  # Right child exists?
                    node.right = Node(int(values[i]))  # Create right child
                    queue.append(node.right)  # Enqueue right child
                i += 1  # Next input token
        if any(v.upper() != "N" for v in values[i:]):  # Extra orphan nodes?
            raise ValueError("Invalid level-order input: extra values")  # Reject invalid tree
        return root  # Return root

    def level_order(root):  # Level-order traversal
        if root is None:  # Empty tree?
            return []  # Return empty list
        queue = deque([root])  # Enqueue root
        result = []  # Store traversal
        while queue:  # While queue nonempty
            node = queue.popleft()  # Dequeue first node
            result.append(node.data)  # Record node
            if node.left is not None:  # Left child exists?
                queue.append(node.left)  # Enqueue left child
            if node.right is not None:  # Right child exists?
                queue.append(node.right)  # Enqueue right child
        return result  # Return traversal

    try:  # Try tree operations
        root = build_tree()  # Build input tree
        print("Level order:", level_order(root))  # Show level order
    except ValueError:  # Catch invalid input
        print("Invalid level-order input")  # Print error


# ==============================================================================
# **Q17. Write a Python program to construct a binary tree using inorder and preorder traversal sequences.**
# ==============================================================================
def run_q17():  # Run Q17
    class Node:  # Binary tree node
        def __init__(self, data):  # Node constructor
            self.data = data  # Store data
            self.left = None  # No left child
            self.right = None  # No right child

    def build_tree(inorder, preorder):  # Reconstruct binary tree
        if not inorder:  # Empty subtree?
            return None  # Return None
        value = preorder[0]  # Preorder starts with root
        root = Node(value)  # Create root
        mid = inorder.index(value)  # Find inorder split
        root.left = build_tree(inorder[:mid], preorder[1:mid + 1])  # Build left subtree
        root.right = build_tree(inorder[mid + 1:], preorder[mid + 1:])  # Build right subtree
        return root  # Return root

    def postorder(root):  # Verify with postorder
        if root is None:  # Empty node?
            return []  # Return empty list
        return postorder(root.left) + postorder(root.right) + [root.data]  # Left, Right, Root

    ino = list(map(int, input("Enter inorder: ").split()))  # Input inorder
    pre = list(map(int, input("Enter preorder: ").split()))  # Input preorder
    if len(ino) != len(pre) or set(ino) != set(pre) or len(set(ino)) != len(ino):  # Check same unique values
        print("Invalid traversals: use the same unique values")  # Reject invalid sequences
    else:  # Matching unique values
        try:  # Try reconstruction
            root = build_tree(ino, pre)  # Build tree
            print("Postorder of constructed tree:", postorder(root))  # Show postorder
        except (ValueError, IndexError):  # Catch inconsistent order
            print("Invalid traversal order")  # Print error


# ==============================================================================
# **Q18. Write a Python program to insert nodes into an AVL tree and perform the required rotations.**
# ==============================================================================
def run_q18():  # Run Q18
    class Node:  # AVL tree node
        def __init__(self, key):  # Node constructor
            self.key = key  # Store key
            self.left = None  # No left child
            self.right = None  # No right child
            self.height = 1  # Leaf height = 1

    def height(node):  # Get node height
        return node.height if node else 0  # Empty height = 0

    def update(node):  # Update node height
        node.height = 1 + max(height(node.left), height(node.right))  # 1 + taller child

    def balance(node):  # Get balance factor
        return height(node.left) - height(node.right) if node else 0  # Left height - right height

    def right_rotate(y):  # Right rotation
        x = y.left  # Left child becomes root
        t = x.right  # Save middle subtree
        x.right = y  # Move old root down
        y.left = t  # Reattach middle subtree
        update(y)  # Update old root first
        update(x)  # Update new root
        return x  # Return new root

    def left_rotate(x):  # Left rotation
        y = x.right  # Right child becomes root
        t = y.left  # Save middle subtree
        y.left = x  # Move old root down
        x.right = t  # Reattach middle subtree
        update(x)  # Update old root first
        update(y)  # Update new root
        return y  # Return new root

    def insert(root, key):  # Insert and rebalance
        if root is None:  # Empty position?
            return Node(key)  # Create leaf
        if key < root.key:  # Smaller key?
            root.left = insert(root.left, key)  # Insert left
        elif key > root.key:  # Larger key?
            root.right = insert(root.right, key)  # Insert right
        else:  # Duplicate key
            return root  # Ignore duplicate
        update(root)  # Update height
        b = balance(root)  # Get balance factor
        if b > 1 and key < root.left.key:  # LL imbalance
            print("LL: Right rotation")  # Print rotation
            return right_rotate(root)  # Rotate right
        if b < -1 and key > root.right.key:  # RR imbalance
            print("RR: Left rotation")  # Print rotation
            return left_rotate(root)  # Rotate left
        if b > 1 and key > root.left.key:  # LR imbalance
            print("LR: Left then right rotation")  # Print rotations
            root.left = left_rotate(root.left)  # Rotate left child left
            return right_rotate(root)  # Rotate root right
        if b < -1 and key < root.right.key:  # RL imbalance
            print("RL: Right then left rotation")  # Print rotations
            root.right = right_rotate(root.right)  # Rotate right child right
            return left_rotate(root)  # Rotate root left
        return root  # Return balanced root

    def preorder(root):  # Root, Left, Right
        if root is None:  # Empty subtree?
            return []  # Return empty list
        return [root.key] + preorder(root.left) + preorder(root.right)  # Combine preorder

    root = None  # Empty AVL tree
    for key in map(int, input("Enter keys: ").split()):  # Input keys
        root = insert(root, key)  # Insert and rebalance
    print("AVL preorder:", preorder(root))  # Show AVL preorder


# ==============================================================================
# **Q19. Write a Python program to represent a graph using an adjacency matrix and perform Depth First Search (DFS).**
# ==============================================================================
def run_q19():  # Run Q19
    n = int(input("Enter number of vertices: "))  # Input vertex count
    graph = [[0] * n for _ in range(n)]  # Create n x n matrix
    e = int(input("Enter number of edges: "))  # Input edge count
    for _ in range(e):  # Read each edge
        u, v = map(int, input("Enter edge u v (0-based): ").split())  # Input endpoints
        if 0 <= u < n and 0 <= v < n:  # Validate vertices
            graph[u][v] = graph[v][u] = 1  # Add undirected edge
        else:  # Invalid vertices
            print("Invalid edge ignored")  # Print message
    print("Adjacency matrix:")  # Matrix heading
    for row in graph:  # Visit rows
        print(row)  # Print row
    visited = set()  # Track visited vertices
    result = []  # Store DFS order

    def dfs(v):  # Recursive DFS
        visited.add(v)  # Mark visited
        result.append(v)  # Record vertex
        for neighbor in range(n):  # Scan neighbors
            if graph[v][neighbor] == 1 and neighbor not in visited:  # Unvisited adjacent vertex?
                dfs(neighbor)  # Recurse into neighbor

    if n > 0:  # Graph nonempty?
        start = int(input("Enter starting vertex (0-based): "))  # Input start vertex
        if 0 <= start < n:  # Validate start
            dfs(start)  # Explore reachable vertices
            print("DFS:", result)  # Show DFS order
        else:  # Invalid start
            print("Invalid starting vertex")  # Print error
    else:  # Empty graph
        print("Graph is empty")  # Print message


# ==============================================================================
# **Q20. Write a Python program to represent a graph using an adjacency list and perform Breadth First Search (BFS).**
# ==============================================================================
def run_q20():  # Run Q20
    from collections import deque  # Import deque
    n = int(input("Enter number of vertices: "))  # Input vertex count
    graph = [[] for _ in range(n)]  # Create adjacency lists
    e = int(input("Enter number of edges: "))  # Input edge count
    for _ in range(e):  # Read each edge
        u, v = map(int, input("Enter edge u v (0-based): ").split())  # Input endpoints
        if 0 <= u < n and 0 <= v < n:  # Validate vertices
            if v not in graph[u]:  # Avoid duplicate edge
                graph[u].append(v)  # Add v to u
            if u not in graph[v]:  # Avoid reverse duplicate
                graph[v].append(u)  # Add u to v
        else:  # Invalid edge
            print("Invalid edge ignored")  # Print message
    for i in range(n):  # Visit vertices
        graph[i].sort()  # Sort neighbor order
        print(i, ":", graph[i])  # Show adjacency list

    def bfs(start):  # Define BFS
        visited = {start}  # Mark start visited
        queue = deque([start])  # Enqueue start
        result = []  # Store BFS order
        while queue:  # While queue nonempty
            v = queue.popleft()  # Dequeue first vertex
            result.append(v)  # Record vertex
            for neighbor in graph[v]:  # Scan neighbors
                if neighbor not in visited:  # Unvisited neighbor?
                    visited.add(neighbor)  # Mark before enqueue
                    queue.append(neighbor)  # Enqueue neighbor
        return result  # Return BFS order

    if n > 0:  # Graph nonempty?
        start = int(input("Enter starting vertex (0-based): "))  # Input start
        if 0 <= start < n:  # Validate start
            print("BFS:", bfs(start))  # Show reachable vertices
        else:  # Invalid start
            print("Invalid starting vertex")  # Print error
    else:  # Empty graph
        print("Graph is empty")  # Print message


# ==============================================================================
# QUESTION SELECTOR
# ==============================================================================
if __name__ == "__main__":  # Run directly
    import sys  # Read CLI arguments
    programs = (  # Question functions
        run_q01,  # Q01
        run_q02,  # Q02
        run_q03,  # Q03
        run_q04,  # Q04
        run_q05,  # Q05
        run_q06,  # Q06
        run_q07,  # Q07
        run_q08,  # Q08
        run_q09,  # Q09
        run_q10,  # Q10
        run_q11,  # Q11
        run_q12,  # Q12
        run_q13,  # Q13
        run_q14,  # Q14
        run_q15,  # Q15
        run_q16,  # Q16
        run_q17,  # Q17
        run_q18,  # Q18
        run_q19,  # Q19
        run_q20,  # Q20
    )  # End tuple
    try:  # Validate selection
        if len(sys.argv) == 1:  # No CLI number
            choice = int(input("Enter question number (1-20): "))  # Input question number
        elif len(sys.argv) == 2:  # One CLI number
            choice = int(sys.argv[1])  # Read question number
        else:  # Extra arguments
            raise ValueError  # Reject command
        if not 1 <= choice <= len(programs):  # Validate range
            raise ValueError  # Reject number
    except (ValueError, EOFError):  # Catch invalid choice
        print("Invalid question number. Choose 1 to 20.")  # Print error
        sys.exit(1)  # Exit with error
    programs[choice - 1]()  # Run selected question
