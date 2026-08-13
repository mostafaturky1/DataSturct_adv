from flask import Flask, render_template, request, redirect
from flask_cors import CORS 

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

app = Flask(__name__)
CORS(app)

lis = []
linked_list = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/list', methods=['POST'])
def list_items():
    global lis
    lis = request.get_json().get('values')
    li = ""

    for item in lis:
        li += f"{item} - "
    li = li.rstrip(" - ") 
    li = f"[{li}]"
    return li

@app.route('/list/add', methods=['POST'])
def add_to_list():
    global lis
    lis = request.get_json().get('values')
    li = ""

    for item in lis:
        li += f"{item} - "
    li = li.rstrip(" - ") 
    li = f"[{li}]"
    return li

@app.route('/list/edit', methods=['POST'])
def edit_item():
    idx = request.get_json().get('index')
    value = request.get_json().get('value')
    if len(lis) == 0:
        return "List is empty", 400

    if 0 < idx <= len(lis):
        lis[idx - 1] = value

    return lis

@app.route('/list/delete', methods=['POST'])
def delete_item():
    idx = request.get_json().get('index')

    if len(lis) == 0:
        return "List is empty", 400

    if 0 < idx <= len(lis):
        lis.pop(idx - 1)
   
    return lis

@app.route('/linked_list', methods=['POST'])
def create_to_linked_list():
    global linked_list
    val = request.get_json().get('values')
    result = ""

    if linked_list is None:
        linked_list = Node(val[0])
        for value in val[1:]:
            temp = linked_list
            while temp.next is not None:
                temp = temp.next
            temp.next = Node(value)
        tmp = linked_list
        while tmp is not None:
            result += f"{tmp.data} -> "
            tmp = tmp.next

    result = result.rstrip(" -> ")
    return result, 200

@app.route('/linked_list/delete', methods=['POST'])
def delete_from_linked_list():
    global linked_list
    index = request.get_json().get('index')
    result = ""

    if linked_list is None:
        return "Linked list is empty. Please create a linked list first.", 400

    temp = linked_list
    tmp = temp
    if index == 1:
        linked_list = linked_list.next
    for _ in range(index - 1):
        if tmp.next is not None:
            temp = tmp
            tmp = tmp.next
            print(f"Current temp: {temp.data}")
            print(f"Current tmp: {tmp.data}") 
    temp.next = tmp.next

    res = linked_list
    while res is not None:
        result += f"{res.data} -> "
        res = res.next

    result = result.rstrip(" -> ")
    return result, 200

@app.route('/linked_list/edit', methods=['POST'])
def edit_linked_list():
    global linked_list
    index = request.get_json().get('index')
    val = request.get_json().get('value')
    result = ""

    if linked_list is None:
        return "Linked list is empty. Please create a linked list first.", 400
    temp = linked_list
    for _ in range(index - 1):
        if temp.next is not None:
            temp = temp.next
    temp.data = val

    tmp = linked_list
    while tmp is not None:
        result += f"{tmp.data} -> "
        tmp = tmp.next
    print(f"Current linked list: {request.get_json()}")
    print(f"Current linked list head: {linked_list.data}")

    result = result.rstrip(" -> ")
    return result, 200

@app.route('/linked_list/insert', methods=['POST'])
def insert_into_linked_list():
    print(f"Current linked list: {request.get_json()}")
    global linked_list
    index = request.get_json().get('index')
    val = request.get_json().get('value')
    position = request.get_json().get('position')
    result = ""

    if linked_list is None:
        return "Linked list is empty. Please create a linked list first.", 400
    if position == "beginning":
        new_node = Node(val)
        new_node.next = linked_list
        linked_list = new_node
        print(f"Current linked list head: {linked_list.data}")

    if position == "specific":
        if index is None or index <= 1:
            new_node = Node(val)
            new_node.next = linked_list
            linked_list = new_node
        else:
            temp = linked_list
            # move to node at position index-1 (node before insertion point)
            for _ in range(index - 2):
                if temp.next is not None:
                    temp = temp.next
                else:
                    break
            # safe insertion: capture next, then insert
            next_node = temp.next
            new_node = Node(val)
            temp.next = new_node
            new_node.next = next_node

    if position == "end":
        temp = linked_list
        while temp.next is not None:
            temp = temp.next
        new_node = Node(val)
        temp.next = new_node

    tmp = linked_list
    while tmp is not None:
        result += f"{tmp.data} -> "
        tmp = tmp.next
    print(f"Current linked list head: {linked_list.data}")

    result = result.rstrip(" -> ")
    return result, 200
