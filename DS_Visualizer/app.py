from flask import Flask, render_template, request, redirect
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

app = Flask(__name__)

lis = []
linked_list = Node(None)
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
def add_to_linked_list():
    global linked_list
    new_node = Node(request.get_json().get('value'))
    if linked_list.next is None:
        linked_list.next = new_node
    else:
        current = linked_list.next
        while current.next is not None:
            current = current.next
        current.next = new_node
    return "Item added to linked list", 200
