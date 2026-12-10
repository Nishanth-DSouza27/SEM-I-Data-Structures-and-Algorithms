"""
Event & Wedding Management System
Main Flask Application Server
--------------------------------------------------------------------------------
A complete educational web platform demonstrating foundational Computer Science
Data Structures and Algorithms implemented strictly from scratch using custom
Python classes (no database, no third-party structure containers).

Modules & Concepts:
- CLO 1: Linked List, Linked FIFO Queue, List-Based LIFO Stack, Shunting-Yard Stack Expression Handling, Iterative vs Recursive Efficiency
- CLO 2: Hierarchical Binary Tree, Binary Search Tree (BST), Adjacency List Graph, BFS & DFS Traversals
- CLO 3: Linear vs Binary Search, Bubble / Selection / Insertion Sorting
"""

import os
from datetime import datetime, timedelta

from flask import Flask, render_template, request, redirect, url_for, flash

# Import custom data structures from ds package
from ds.linked_list import LinkedList
from ds.queue_ds import BookingQueue
from ds.stack_ds import ActionStack
from ds.expression_stack import BudgetExpressionEvaluator
from ds.binary_tree import BinaryTree
from ds.bst import BinarySearchTree
from ds.graph import Graph
from ds.algorithms import (
    linear_search,
    binary_search,
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    compare_iterative_vs_recursive,
    SORT_ALGORITHMS,
    run_sort,
    compare_all_sorts,
    linear_search_field,
    binary_search_field,
    run_analysis_workflow
)
from ds.heap import heap_demo
from ds.greedy import activity_selection
import random

app = Flask(__name__)
app.secret_key = "eventaura-wedding-ds-secret-key-2026"


# ==============================================================================
# IN-MEMORY SYSTEM STATE CONTAINERS (Zero external databases)
# ==============================================================================
guest_list = LinkedList()
booking_queue = BookingQueue()
approved_bookings = []
undo_stack = ActionStack()
event_tree = BinaryTree("Royal Wedding Gala", "Master Wedding Milestone Event")
event_bst = BinarySearchTree()
venue_graph = Graph()


def populate_sample_data():
    """Populate realistic, coordinated wedding sample data across all memory structures."""
    # 1. Clear existing structures
    guest_list.clear()
    booking_queue.clear()
    approved_bookings.clear()
    undo_stack.clear()

    # 2. Populate Singly Linked List (Guests & Vendors)
    sample_guests = [
        {"name": "Lady Eleanor Vance", "phone": "+1 (555) 234-8910", "category": "VIP", "rsvp_status": "Confirmed"},
        {"name": "Lord Henry Dashwood", "phone": "+1 (555) 872-1049", "category": "VIP", "rsvp_status": "Confirmed"},
        {"name": "Marianne Dashwood", "phone": "+1 (555) 901-3421", "category": "Bride Family", "rsvp_status": "Confirmed"},
        {"name": "Charles Bingley", "phone": "+1 (555) 431-9872", "category": "Groom Family", "rsvp_status": "Confirmed"},
        {"name": "Lady Catherine de Bourgh", "phone": "+1 (555) 129-8734", "category": "VIP", "rsvp_status": "Declined"},
        {"name": "Captain Frederick Wentworth", "phone": "+1 (555) 762-3901", "category": "Close Friend", "rsvp_status": "Pending"},
        {"name": "Anne Elliot", "phone": "+1 (555) 651-4098", "category": "Close Friend", "rsvp_status": "Confirmed"},
        {"name": "Blossom Floral Designers", "phone": "+1 (555) 890-1234", "category": "Vendor", "rsvp_status": "Confirmed"},
        {"name": "Gourmet Feast Catering", "phone": "+1 (555) 543-9876", "category": "Vendor", "rsvp_status": "Confirmed"}
    ]
    for g in sample_guests:
        guest_list.insert_at_end(g)

    # 3. Populate Linked FIFO Queue (Booking & RSVP Requests)
    sample_bookings = [
        {
            "request_id": "REQ-101",
            "client_name": "Sophia Bennett & James Sterling",
            "event_type": "Grand Wedding Ceremony & Reception",
            "event_date": "2026-10-18",
            "duration_days": 3,
            "end_date": "2026-10-21",
            "guest_count": 220,
            "special_request": "Floral entrance archway and vegan banquet table",
            "submitted_at": "2026-09-20 10:15:00"
        },
        {
            "request_id": "REQ-102",
            "client_name": "Victoria Crawford & William Darcy",
            "event_type": "Traditional Sacred Ceremony",
            "event_date": "2026-10-19",
            "duration_days": 1,
            "end_date": "2026-10-20",
            "guest_count": 180,
            "special_request": "Live harpist and candlelit aisle",
            "submitted_at": "2026-09-21 14:30:00"
        },
        {
            "request_id": "REQ-103",
            "client_name": "Camilla Thorne & Julian Blackwood",
            "event_type": "Sangeet & Haldi Celebration",
            "event_date": "2026-10-20",
            "duration_days": 2,
            "end_date": "2026-10-22",
            "guest_count": 150,
            "special_request": "Outdoor yellow marigold mandap and dance floor",
            "submitted_at": "2026-09-22 09:45:00"
        },
        {
            "request_id": "REQ-104",
            "client_name": "Lord Ravenscroft & Evelyn Ward",
            "event_type": "Autumn Masquerade Reception",
            "event_date": "2026-10-21",
            "duration_days": 3,
            "end_date": "2026-10-24",
            "guest_count": 140,
            "special_request": "Mask table and midnight dessert buffet",
            "submitted_at": "2026-09-23 11:00:00"
        },
        {
            "request_id": "REQ-105",
            "client_name": "Isabella Gomez & Mateo Rossi",
            "event_type": "Intimate Sunset Reception",
            "event_date": "2026-10-22",
            "duration_days": 2,
            "end_date": "2026-10-24",
            "guest_count": 90,
            "special_request": "Ocean-view terrace setup and champagne tower",
            "submitted_at": "2026-09-24 16:20:00"
        },
        {
            "request_id": "REQ-106",
            "client_name": "Lucas Vance & Clara Oswald",
            "event_type": "Silver Anniversary Banquet",
            "event_date": "2026-10-24",
            "duration_days": 2,
            "end_date": "2026-10-26",
            "guest_count": 110,
            "special_request": "Vintage photo gallery and jazz trio",
            "submitted_at": "2026-09-25 15:45:00"
        }
    ]
    for b in sample_bookings:
        booking_queue.enqueue(b)

    # 4. Populate Approved Bookings
    approved_bookings.append({
        "request_id": "REQ-099",
        "client_name": "Lady Beatrice & Lord Alistair",
        "event_type": "Royal Palace Ceremony",
        "event_date": "2026-10-02",
        "guest_count": 300,
        "approved_at": "2026-09-18 11:00:00"
    })

    # 5. Populate Binary Tree (Event Hierarchy)
    event_tree.reset_default_tree()

    # 6. Populate Binary Search Tree (BST)
    # Balanced insertion sequence to demonstrate left and right branching
    event_bst.root = None
    event_bst._count = 0
    bst_seed = [
        (200, "Grand Palace Wedding Gala", "Sophia & James", "2026-10-18", 35000, "Grand Palace Ballroom"),
        (100, "Morning Sacred Ceremony", "Victoria & William", "2026-11-04", 18000, "Heritage Cathedral Hall"),
        (300, "Twilight Terrace Reception", "Isabella & Mateo", "2026-12-05", 22000, "Sunset Beach Resort"),
        (50, "Intimate Mehendi Brunch", "Camilla & Julian", "2026-11-19", 9500, "Royal Orchid Garden"),
        (150, "Sangeet Music & Dance Fest", "Camilla & Julian", "2026-11-20", 14000, "Grand Palace Ballroom"),
        (250, "Golden Anniversary Dinner", "Lord & Lady Vance", "2026-12-15", 12000, "Rosewood Manor"),
        (350, "New Year Gala Celebration", "EventAura Guild", "2026-12-31", 45000, "Grand Palace Ballroom")
    ]
    for item in bst_seed:
        event_bst.insert(*item)

    # 7. Populate Graph (Venues & Logistics Routes)
    venue_graph.load_sample_logistics_network()

    # 8. Push initialization mark to Undo Stack
    undo_stack.push("INITIALIZE_SAMPLE_DATA", "system", {}, "Loaded pre-defined sample wedding dataset")


# Populate initial seed data on startup
populate_sample_data()


# ==============================================================================
# ROUTE 1: DASHBOARD & SYSTEM OVERVIEW
# ==============================================================================
@app.route('/')
def index():
    return render_template(
        'index.html',
        guest_count=guest_list.size(),
        queue_count=booking_queue.size(),
        undo_count=undo_stack.size(),
        bst_count=event_bst.size()
    )


@app.route('/load-sample-data', methods=['POST'])
def load_sample_data():
    populate_sample_data()
    flash("✨ Sample wedding dataset successfully loaded into all memory data structures!", "success")
    return redirect(url_for('index'))


# ==============================================================================
# ROUTE 2: GUEST & VENDOR MANAGEMENT (LINKED LIST - CLO1 & CLO3)
# ==============================================================================
@app.route('/guests')
def guests_view():
    return render_template(
        'guests.html',
        guests=guest_list.display(),
        guest_count=guest_list.size(),
        search_results=None,
        sort_results=None
    )


@app.route('/guests/add', methods=['POST'])
def add_guest():
    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    category = request.form.get('category', 'Close Friend')
    rsvp_status = request.form.get('rsvp_status', 'Pending')
    insert_mode = request.form.get('insert_mode', 'end')
    position = request.form.get('position', '1')

    if not name or not phone:
        flash("Guest Name and Contact number are required fields.", "error")
        return redirect(url_for('guests_view'))

    data = {
        'name': name,
        'phone': phone,
        'category': category,
        'rsvp_status': rsvp_status
    }

    success = False
    msg = ""

    if insert_mode == 'beginning':
        success = guest_list.insert_at_beginning(data)
        msg = f"Inserted '{name}' at Beginning of Linked List (Head) in O(1) time."
    elif insert_mode == 'position':
        try:
            pos = int(position)
            success, msg = guest_list.insert_at_position(data, pos)
        except ValueError:
            flash("Invalid position value. Must be a valid integer.", "error")
            return redirect(url_for('guests_view'))
    else:  # default 'end'
        success = guest_list.insert_at_end(data)
        msg = f"Inserted '{name}' at End of Linked List (Tail) in O(n) time."

    if success:
        # Record on Undo Stack
        undo_stack.push(
            action_type="ADD_GUEST",
            entity="guest",
            payload={"name": name, "data": data, "mode": insert_mode, "position": position},
            description=f"Added guest '{name}' ({category}) to Seating List"
        )
        flash(msg, "success")
    else:
        flash(msg, "error")

    return redirect(url_for('guests_view'))


@app.route('/guests/delete', methods=['POST'])
def delete_guest():
    name = request.form.get('name', '').strip()
    if not name:
        flash("Please provide a guest name to delete.", "error")
        return redirect(url_for('guests_view'))

    deleted_data, error_msg = guest_list.delete_by_name(name)
    if deleted_data:
        # Record on Undo Stack for recovery
        undo_stack.push(
            action_type="DELETE_GUEST",
            entity="guest",
            payload=deleted_data,
            description=f"Deleted guest '{deleted_data['name']}' from Linked List"
        )
        flash(f"Removed '{deleted_data['name']}' from the Linked List. Action recorded on Undo Stack.", "success")
    else:
        flash(error_msg, "error")

    return redirect(url_for('guests_view'))


@app.route('/guests/update', methods=['POST'])
def update_guest():
    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    rsvp_status = request.form.get('rsvp_status', '').strip()

    if not name:
        flash("Guest name is required for update.", "error")
        return redirect(url_for('guests_view'))

    updates = {}
    if phone:
        updates['phone'] = phone
    if rsvp_status:
        updates['rsvp_status'] = rsvp_status

    if not updates:
        flash("No fields were modified.", "info")
        return redirect(url_for('guests_view'))

    success, old_data, msg = guest_list.update(name, updates)
    if success:
        undo_stack.push(
            action_type="UPDATE_GUEST",
            entity="guest",
            payload={"name": old_data['name'], "old_data": old_data},
            description=f"Updated details for guest '{name}'"
        )
        flash(msg, "success")
    else:
        flash(msg, "error")

    return redirect(url_for('guests_view'))


@app.route('/guests/search-algo', methods=['POST'])
def search_guest_algo():
    query = request.form.get('query', '').strip()
    algo = request.form.get('algo', 'both')

    records = guest_list.to_list()
    if not records:
        flash("Guest list is empty. Add guests or load sample data first.", "warning")
        return redirect(url_for('guests_view'))

    search_results = {'query': query}

    # 1. Linear Search
    item_lin, idx_lin, comps_lin, steps_lin = linear_search(records, query)
    search_results['linear'] = {
        'found': (item_lin is not None),
        'index': idx_lin,
        'comparisons': comps_lin,
        'scanned_count': len(records)
    }

    # 2. Binary Search (Requires sorted array)
    sorted_records, _, _ = merge_sort(records, key='name')
    item_bin, idx_bin, comps_bin, steps_bin = binary_search(sorted_records, query)
    search_results['binary'] = {
        'found': (item_bin is not None),
        'index': idx_bin,
        'comparisons': comps_bin
    }

    if algo == 'binary':
        search_results['steps'] = steps_bin
    else:
        search_results['steps'] = steps_lin

    return render_template(
        'guests.html',
        guests=guest_list.display(),
        guest_count=guest_list.size(),
        search_results=search_results,
        sort_results=None
    )


@app.route('/guests/sort-algo', methods=['POST'])
def sort_guests_algo():
    algo = request.form.get('algo', 'merge')
    key = request.form.get('key', 'rsvp_status')
    reverse = (request.form.get('order', 'asc') == 'desc')
    if algo not in SORT_ALGORITHMS:
        algo = 'merge'
    if key not in ('rsvp_status', 'category'):
        key = 'rsvp_status'

    records = guest_list.to_list()
    if not records:
        flash("Guest list is empty. Add records first.", "warning")
        return redirect(url_for('guests_view'))

    res = run_sort(algo, records, key, reverse)
    sort_results = {
        'algo_name': f"{res['name']} ({res['complexity']}) - {'Descending' if reverse else 'Ascending'}",
        'comparisons': res['comparisons'],
        'swaps': res['ops'],
        'op_label': res['op_label'],
        'time_us': res['time_us'],
        'sorted_items': res['sorted']
    }

    return render_template(
        'guests.html',
        guests=guest_list.display(),
        guest_count=guest_list.size(),
        search_results=None,
        sort_results=sort_results
    )


# ==============================================================================
# ROUTE 3: RSVP & BOOKING QUEUE (LINKED FIFO QUEUE - CLO1)
# ==============================================================================
@app.route('/queue')
def queue_view():
    return render_template(
        'queue.html',
        pending_queue=booking_queue.to_list(),
        queue_count=booking_queue.size(),
        approved_bookings=approved_bookings,
        approved_count=len(approved_bookings),
        next_in_line=booking_queue.peek()
    )


@app.route('/queue/enqueue', methods=['POST'])
def enqueue_booking():
    client_name = request.form.get('client_name', '').strip()
    event_type = request.form.get('event_type', 'Grand Wedding Ceremony & Reception')
    event_date = request.form.get('event_date', '')
    duration_days = request.form.get('duration_days', '1').strip()
    guest_count = request.form.get('guest_count', '100')
    special_request = request.form.get('special_request', '').strip()

    if not client_name or not event_date:
        flash("Client Name and Event Date are required.", "error")
        return redirect(url_for('queue_view'))

    try:
        dur = max(1, int(duration_days)) if duration_days.isdigit() else 1
    except Exception:
        dur = 1

    try:
        dt_start = datetime.strptime(event_date, "%Y-%m-%d")
        dt_end = dt_start + timedelta(days=dur)
        end_date = dt_end.strftime("%Y-%m-%d")
    except Exception:
        end_date = event_date

    req_id = f"REQ-{100 + booking_queue.size() + len(approved_bookings) + 1}"
    data = {
        'request_id': req_id,
        'client_name': client_name,
        'event_type': event_type,
        'event_date': event_date,
        'duration_days': dur,
        'end_date': end_date,
        'guest_count': int(guest_count) if guest_count.isdigit() else 100,
        'special_request': special_request,
        'submitted_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    booking_queue.enqueue(data)

    undo_stack.push(
        action_type="ENQUEUE_BOOKING",
        entity="booking",
        payload=data,
        description=f"Enqueued booking request '{req_id}' for {client_name}"
    )

    flash(f"Booking request '{req_id}' enqueued to rear in O(1) time.", "success")
    return redirect(url_for('queue_view'))


@app.route('/queue/dequeue', methods=['POST'])
def dequeue_booking():
    booking_data, err = booking_queue.dequeue()
    if err:
        flash(err, "warning")
        return redirect(url_for('queue_view'))

    booking_data['approved_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    approved_bookings.insert(0, booking_data)

    undo_stack.push(
        action_type="DEQUEUE_BOOKING",
        entity="booking",
        payload=booking_data,
        description=f"Approved and dequeued booking '{booking_data['request_id']}'"
    )

    flash(f"Approved and dequeued booking '{booking_data['request_id']}' for {booking_data['client_name']} in O(1) FIFO order.", "success")
    return redirect(url_for('queue_view'))


# ==============================================================================
# ROUTE 4: UNDO HISTORY & LIFO ACTION STACK (CLO1)
# ==============================================================================
@app.route('/undo')
def undo_view():
    return render_template(
        'undo.html',
        stack_items=undo_stack.to_list(),
        undo_count=undo_stack.size()
    )


@app.route('/undo/pop', methods=['POST'])
def undo_action():
    action, err = undo_stack.pop()
    if err:
        flash(err, "warning")
        return redirect(url_for('undo_view'))

    act_type = action.get('action_type')
    payload = action.get('payload', {})

    # Revert logic based on operation type
    if act_type == 'ADD_GUEST':
        # Revert add by deleting the added guest
        guest_name = payload.get('name')
        guest_list.delete_by_name(guest_name)
        flash(f"Undone: Removed added guest '{guest_name}' from Linked List.", "info")

    elif act_type == 'DELETE_GUEST':
        # Revert delete by re-inserting
        guest_list.insert_at_end(payload)
        flash(f"Undone: Restored deleted guest '{payload.get('name')}' back to Linked List.", "info")

    elif act_type == 'UPDATE_GUEST':
        # Revert update by restoring previous fields
        old_data = payload.get('old_data', {})
        guest_list.update(payload.get('name'), old_data)
        flash(f"Undone: Reverted modifications for guest '{payload.get('name')}'.", "info")

    elif act_type == 'ENQUEUE_BOOKING':
        # Undo enqueue: rebuild queue excluding the last enqueued item
        items = booking_queue.to_list()
        req_id = payload.get('request_id')
        booking_queue.clear()
        for it in items:
            if it.get('request_id') != req_id:
                booking_queue.enqueue(it)
        flash(f"Undone: Cancelled enqueued request '{req_id}'.", "info")

    elif act_type == 'DEQUEUE_BOOKING':
        # Revert dequeue: remove from approved list and re-enqueue at front
        req_id = payload.get('request_id')
        global approved_bookings
        approved_bookings = [b for b in approved_bookings if b.get('request_id') != req_id]

        # Re-enqueue item at front by temporarily emptying queue
        old_items = booking_queue.to_list()
        booking_queue.clear()
        booking_queue.enqueue(payload)
        for it in old_items:
            booking_queue.enqueue(it)
        flash(f"Undone: Returned approved booking '{req_id}' back to the front of queue.", "info")

    else:
        flash(f"Undone action: {action.get('description')}", "info")

    return redirect(url_for('undo_view'))


@app.route('/undo/clear', methods=['POST'])
def clear_undo_stack():
    undo_stack.clear()
    flash("Undo stack cleared.", "info")
    return redirect(url_for('undo_view'))


# ==============================================================================
# ROUTE 5: BUDGET CALCULATOR (STACK EXPRESSION PARSING - CLO1)
# ==============================================================================
@app.route('/budget', methods=['GET', 'POST'])
def budget_view():
    expression = "(venue + catering * 2) - discount"
    variables = dict(BudgetExpressionEvaluator.DEFAULT_VARIABLES)
    postfix_tokens = []
    conversion_steps = []
    eval_steps = []
    final_result = None
    postfix_str = ""

    if request.method == 'POST':
        expression = request.form.get('expression', expression).strip()

        # Update variable rates from form
        for key in variables.keys():
            val = request.form.get(key)
            if val is not None and val != "":
                try:
                    variables[key] = float(val)
                except ValueError:
                    pass

        # Step 1: Infix to Postfix
        tokens, steps, err = BudgetExpressionEvaluator.infix_to_postfix(expression)
        if err:
            flash(err, "error")
        else:
            postfix_tokens = tokens
            conversion_steps = steps
            postfix_str = " ".join(tokens)

            # Step 2: Evaluate Postfix
            res, esteps, err2 = BudgetExpressionEvaluator.evaluate_postfix(tokens, variables)
            if err2:
                flash(err2, "error")
            else:
                eval_steps = esteps
                final_result = res
                flash(f"Budget calculated: ₹{final_result:,.2f}", "success")

    return render_template(
        'budget.html',
        expression=expression,
        variables=variables,
        conversion_steps=conversion_steps,
        eval_steps=eval_steps,
        final_result=final_result,
        postfix_str=postfix_str
    )


# ------------------------------------------------------------------------------
# Phase 2 animation helpers (presentation only - no data-structure logic here).
# A route stores a small "what just happened" note; the next page view reads it
# once and the browser replays it as a moving-node animation.
# ------------------------------------------------------------------------------
_anim = {}


def _graph_payload():
    """Nodes and directed edges of the venue graph, for the animated node view."""
    return {
        'nodes': [{'id': n, 'category': m.get('category', '')} for n, m in venue_graph.nodes.items()],
        'edges': [{'a': u, 'b': e['to'], 'd': e['distance']}
                  for u, es in venue_graph.adj_list.items() for e in es]
    }


def _bst_delete_info(k):
    """Collect what the delete animation needs BEFORE the node is removed."""
    cur, path = event_bst.root, []
    while cur is not None:
        path.append(cur.key)
        if k == cur.key:
            succ = None
            if cur.left and cur.right:
                case, succ = 'two', event_bst.min_value_node(cur.right).key
            else:
                case = 'one' if (cur.left or cur.right) else 'leaf'
            return {'type': 'delete', 'key': k, 'path': path, 'case': case,
                    'succ': succ, 'old_tree': event_bst.to_tree_dict()}
        cur = cur.left if k < cur.key else cur.right
    return None


# ==============================================================================
# ROUTE 6: EVENT HIERARCHY (BINARY TREE & PURE CSS - CLO2)
# ==============================================================================
@app.route('/hierarchy')
def hierarchy_view():
    return render_template(
        'hierarchy.html',
        tree_dict=event_tree.to_dict(),
        preorder=event_tree.preorder_traversal(),
        inorder=event_tree.inorder_traversal(),
        postorder=event_tree.postorder_traversal(),
        total_nodes=event_tree.count_nodes(),
        tree_height=event_tree.get_height(),
        available_parents=event_tree.get_all_node_names(),
        anim=_anim.pop('hierarchy', None)
    )


@app.route('/hierarchy/add', methods=['POST'])
def add_tree_node():
    parent_name = request.form.get('parent_name', '').strip()
    child_name = request.form.get('child_name', '').strip()
    side = request.form.get('side', 'left').strip()
    details = request.form.get('details', '').strip()

    if not parent_name or not child_name:
        flash("Parent name and Sub-event name are required.", "error")
        return redirect(url_for('hierarchy_view'))

    success, msg = event_tree.add_child(parent_name, child_name, side=side, details=details)
    if success:
        _anim['hierarchy'] = {'type': 'add', 'name': child_name, 'parent': event_tree.find_node(parent_name).name}
        flash(msg, "success")
    else:
        flash(msg, "error")

    return redirect(url_for('hierarchy_view'))


@app.route('/hierarchy/reset', methods=['POST'])
def reset_hierarchy():
    event_tree.reset_default_tree()
    flash("Event hierarchy reset to default binary celebration structure.", "info")
    return redirect(url_for('hierarchy_view'))


# ==============================================================================
# ROUTE 7: EVENT BOOKINGS STORAGE (BINARY SEARCH TREE - CLO2)
# ==============================================================================
@app.route('/search_tree')
def search_tree_view():
    return render_template(
        'search_tree.html',
        bst_events=event_bst.inorder(),
        searched_key=None,
        search_completed=False,
        found_event=None,
        search_path=[],
        step_logs=[],
        comparisons=0,
        tree=event_bst.to_tree_dict(),
        anim=_anim.pop('bst', None)
    )


@app.route('/search_tree/insert', methods=['POST'])
def insert_bst_event():
    key = request.form.get('key', '').strip()
    event_name = request.form.get('event_name', '').strip()
    client_name = request.form.get('client_name', '').strip()
    event_date = request.form.get('event_date', '')
    budget = request.form.get('budget', '10000')
    venue = request.form.get('venue', 'Ballroom')

    if not key or not event_name or not client_name:
        flash("Booking ID, Event Title, and Client Name are required.", "error")
        return redirect(url_for('search_tree_view'))

    try:
        k = int(key)
        b = float(budget)
    except ValueError:
        flash("Booking ID must be an integer, and Budget must be a numeric value.", "error")
        return redirect(url_for('search_tree_view'))

    success, msg = event_bst.insert(k, event_name, client_name, event_date, b, venue)
    if success:
        _anim['bst'] = {'type': 'insert', 'key': k, 'path': event_bst.search(k)[1]}
        flash(msg, "success")
    else:
        flash(msg, "error")

    return redirect(url_for('search_tree_view'))


@app.route('/search_tree/search', methods=['POST'])
def search_bst_event():
    key = request.form.get('key', '').strip()
    if not key:
        flash("Please enter a Booking ID to search.", "warning")
        return redirect(url_for('search_tree_view'))

    try:
        k = int(key)
    except ValueError:
        flash("Booking ID must be a valid integer.", "error")
        return redirect(url_for('search_tree_view'))

    found_event, path, step_logs, comparisons = event_bst.search(k)

    return render_template(
        'search_tree.html',
        bst_events=event_bst.inorder(),
        searched_key=k,
        search_completed=True,
        found_event=found_event,
        search_path=path,
        step_logs=step_logs,
        comparisons=comparisons,
        tree=event_bst.to_tree_dict(),
        anim=None
    )


@app.route('/search_tree/delete', methods=['POST'])
def delete_bst_event():
    key = request.form.get('key', '').strip()
    if not key:
        flash("Please provide a Booking ID to delete.", "error")
        return redirect(url_for('search_tree_view'))

    try:
        k = int(key)
    except ValueError:
        flash("Booking ID must be an integer.", "error")
        return redirect(url_for('search_tree_view'))

    del_info = _bst_delete_info(k)
    success, msg = event_bst.delete(k)
    if success:
        if del_info:
            _anim['bst'] = del_info
        flash(msg, "success")
    else:
        flash(msg, "error")

    return redirect(url_for('search_tree_view'))


# ==============================================================================
# ROUTE 8: VENUE LOGISTICS NETWORK (GRAPH & TRAVERSALS - CLO2)
# ==============================================================================
@app.route('/venue_graph')
def venue_graph_view():
    return render_template(
        'venue_graph.html',
        nodes=venue_graph.nodes,
        adj_list=venue_graph.get_adjacency_list(),
        traversal_order=None,
        selected_start=None,
        selected_type='bfs',
        trace_steps=[],
        reachable_count=0,
        graph_json=_graph_payload(),
        events=[],
        anim=_anim.pop('graph', None)
    )


@app.route('/venue_graph/add-node', methods=['POST'])
def add_graph_node():
    name = request.form.get('name', '').strip()
    category = request.form.get('category', 'Venue')
    desc = request.form.get('description', '').strip()

    if not name:
        flash("Location name cannot be blank.", "error")
        return redirect(url_for('venue_graph_view'))

    success, msg = venue_graph.add_node(name, category, desc)
    if success:
        _anim['graph'] = {'type': 'node', 'name': name}
        flash(msg, "success")
    else:
        flash(msg, "error")

    return redirect(url_for('venue_graph_view'))


@app.route('/venue_graph/add-edge', methods=['POST'])
def add_graph_edge():
    u = request.form.get('u', '').strip()
    v = request.form.get('v', '').strip()
    dist = request.form.get('distance', '').strip()
    route_name = request.form.get('route_name', '').strip()
    bidirectional = (request.form.get('bidirectional') == '1')

    success, msg = venue_graph.add_edge(u, v, dist, route_name, bidirectional)
    if success:
        _anim['graph'] = {'type': 'edge', 'u': u, 'v': v}
        flash(msg, "success")
    else:
        flash(msg, "error")

    return redirect(url_for('venue_graph_view'))


@app.route('/venue_graph/traverse', methods=['POST'])
def traverse_graph():
    start_node = request.form.get('start_node', '').strip()
    traversal_type = request.form.get('traversal_type', 'bfs')

    if not start_node or start_node not in venue_graph.nodes:
        flash("Please select a valid starting location.", "error")
        return redirect(url_for('venue_graph_view'))

    traversal_order = []
    trace_steps = []
    reachable_count = 0

    if traversal_type == 'bfs':
        traversal_order, _, trace_steps, reachable_count = venue_graph.bfs(start_node)
        flash(f"BFS traversal executed: Discovered {reachable_count} reachable locations in level-order.", "success")
    else:  # dfs
        traversal_order, trace_steps, reachable_count = venue_graph.dfs(start_node)
        flash(f"DFS traversal executed: Discovered {reachable_count} reachable locations in depth-first order.", "success")

    return render_template(
        'venue_graph.html',
        nodes=venue_graph.nodes,
        adj_list=venue_graph.get_adjacency_list(),
        traversal_order=traversal_order,
        selected_start=start_node,
        selected_type=traversal_type,
        trace_steps=trace_steps,
        reachable_count=reachable_count,
        graph_json=_graph_payload(),
        events=venue_graph.last_events,
        anim=None
    )


@app.route('/venue_graph/reset', methods=['POST'])
def reload_sample_graph():
    venue_graph.load_sample_logistics_network()
    flash("Venue logistics graph reset to default network.", "info")
    return redirect(url_for('venue_graph_view'))


# ==============================================================================
# ROUTE 9: EFFICIENCY LAB (ITERATIVE VS RECURSIVE BENCHMARK - CLO1)
# ==============================================================================
@app.route('/efficiency')
def efficiency_view():
    default_expenses = [5000, 1200, 2500, 1800, 800, 400, 600, 1500, 950, 3200, 1100, 750, 2200, 1650, 450]
    report = compare_iterative_vs_recursive(default_expenses, repetitions=1000)
    raw_input = ", ".join(str(x) for x in default_expenses)

    return render_template(
        'efficiency.html',
        report=report,
        raw_input=raw_input
    )


@app.route('/efficiency/run', methods=['POST'])
def run_efficiency_benchmark():
    raw_input = request.form.get('expense_list', '').strip()
    reps_str = request.form.get('reps', '1000').strip()

    expenses = []
    for item in raw_input.split(','):
        cleaned = item.strip().replace('$', '').replace('₹', '')
        if cleaned:
            try:
                expenses.append(float(cleaned))
            except ValueError:
                pass

    if not expenses:
        flash("Please provide at least one valid numeric expense.", "error")
        return redirect(url_for('efficiency_view'))

    reps = int(reps_str) if reps_str.isdigit() else 1000
    report = compare_iterative_vs_recursive(expenses, repetitions=reps)
    flash(f"Benchmark executed over {len(expenses)} items ({reps:,} repetitions).", "success")

    return render_template(
        'efficiency.html',
        report=report,
        raw_input=raw_input
    )


# ==============================================================================
# ROUTE 11: DATA LAB - SEARCH, SORT, ANALYSIS WORKFLOW & HEAP (CLO3 / PHASE 3)
# ==============================================================================
def _money(v):
    """'₹35,000.00' -> 35000.0 (BST stores budget as a display string)."""
    try:
        return float(str(v).replace('$', '').replace('₹', '').replace(',', ''))
    except ValueError:
        return 0.0


# dataset name -> (label, field list [(key, label)], loader)
def _load_dataset(name):
    if name == 'guests':
        return guest_list.to_list()
    if name == 'requests':
        return booking_queue.to_list()
    rows = event_bst.inorder()                     # default: bookings
    for r in rows:
        r['budget'] = _money(r['budget'])
    return rows


DATASETS = {
    'bookings': {
        'label': 'Event Bookings (BST)',
        'fields': [('key', 'Booking ID'), ('event_name', 'Event Title'), ('client_name', 'Client'),
                   ('event_date', 'Event Date'), ('budget', 'Budget'), ('venue', 'Venue')],
        'numeric': ['key', 'budget'], 'id': 'key'},
    'guests': {
        'label': 'Guests & Vendors (Linked List)',
        'fields': [('name', 'Name'), ('phone', 'Phone'), ('category', 'Category'),
                   ('rsvp_status', 'RSVP Status')],
        'numeric': [], 'id': 'name'},
    'requests': {
        'label': 'Pending Booking Requests (Queue)',
        'fields': [('request_id', 'Request ID'), ('client_name', 'Client'), ('event_type', 'Event Type'),
                   ('event_date', 'Start Date'), ('duration_days', 'Duration (Days)'),
                   ('end_date', 'End Date'), ('guest_count', 'Guest Count')],
        'numeric': ['guest_count', 'duration_days'], 'id': 'request_id'},
}

# Dedicated dataset fields for Linear & Binary Search
SEARCH_DATASETS = {
    'bookings': {
        'label': 'Event Bookings (BST)',
        'fields': [('key', 'Booking ID'), ('venue', 'Venue')],
        'numeric': ['key'], 'id': 'key'},
    'guests': {
        'label': 'Guests & Vendors (Linked List)',
        'fields': [('name', 'Name')],
        'numeric': [], 'id': 'name'},
    'requests': {
        'label': 'Pending Booking Requests (Queue)',
        'fields': [('request_id', 'Request ID')],
        'numeric': [], 'id': 'request_id'},
}

# Dedicated dataset fields for Priority Processing (Heap)
HEAP_DATASETS = {
    'bookings': {
        'label': 'Event Bookings (BST)',
        'fields': [('budget', 'Budget'), ('event_date', 'Event Date')],
        'numeric': ['budget'], 'id': 'key'},
    'guests': {
        'label': 'Guests & Vendors (Linked List)',
        'fields': [('category', 'Category'), ('rsvp_status', 'RSVP Status')],
        'numeric': [], 'id': 'name'},
}

# Dedicated dataset fields for Sorting
SORT_DATASETS = {
    'bookings': {
        'label': 'Event Bookings (BST)',
        'fields': [('key', 'Booking ID'), ('budget', 'Budget'), ('event_date', 'Event Date')],
        'numeric': ['key', 'budget'], 'id': 'key'},
    'guests': {
        'label': 'Guests & Vendors (Linked List)',
        'fields': [('rsvp_status', 'RSVP Status'), ('category', 'Category')],
        'numeric': [], 'id': 'name'},
}


def _lab_ds(name):
    return name if name in DATASETS else 'bookings'


def _lab_field(ds, field):
    keys = [f[0] for f in DATASETS[ds]['fields']]
    return field if field in keys else keys[0]


def _lab_search_field(ds, field):
    ds = _lab_ds(ds)
    keys = [f[0] for f in SEARCH_DATASETS[ds]['fields']]
    return field if field in keys else keys[0]


def _lab_sort_ds(name):
    return name if name in SORT_DATASETS else 'bookings'


def _lab_sort_field(ds, field):
    ds = _lab_sort_ds(ds)
    keys = [f[0] for f in SORT_DATASETS[ds]['fields']]
    return field if field in keys else keys[0]


def _lab_heap_ds(name):
    return name if name in HEAP_DATASETS else 'bookings'


def _lab_heap_field(ds, field):
    ds = _lab_heap_ds(ds)
    keys = [f[0] for f in HEAP_DATASETS[ds]['fields']]
    return field if field in keys else keys[0]


def _synthetic(records, fields, n, seed=7):
    """Make n scaled-up records with the same fields, so timings become visible."""
    rnd = random.Random(seed)
    words = ['Rose', 'Lily', 'Royal', 'Grand', 'Palace', 'Garden', 'Pearl', 'Ivory', 'Golden', 'Velvet']
    out = []
    for i in range(n):
        row = {}
        for k, _ in fields:
            sample = records[0].get(k, '') if records else ''
            if isinstance(sample, (int, float)):
                row[k] = rnd.randint(1, n * 10)
            else:
                row[k] = f"{rnd.choice(words)} {rnd.choice(words)} {rnd.randint(1, 999)}"
        out.append(row)
    return out


def _lab_ctx(**kw):
    ctx = {
        'datasets': DATASETS, 'search_datasets': SEARCH_DATASETS,
        'sort_datasets': SORT_DATASETS, 'heap_datasets': HEAP_DATASETS,
        'sort_algos': SORT_ALGORITHMS,
        'ds': 'bookings', 'field': 'key', 'result_tab': None,
        'search': None, 'sort': None, 'workflow': None, 'heap': None,
        'form': {}, 'record_count': len(_load_dataset(kw.get('ds', 'bookings')))
    }
    ctx.update(kw)
    ctx['record_count'] = len(_load_dataset(ctx['ds']))
    ctx['charts'] = [_build_chart(i, *c) for i, c in enumerate(VIZ_CHARTS)]
    return ctx


@app.route('/data-lab')
def data_lab_view():
    return render_template('data_lab.html', **_lab_ctx())


# Ready-made charts shown automatically at the top of the Data Lab (no input needed).
VIZ_CHARTS = [
    ('bookings', 'venue',        'budget', 'pie',   'Event Budget by Venue'),
    ('guests',   'category',     'count',  'donut', 'Guests & Vendors by Category'),
    ('guests',   'rsvp_status',  'count',  'pie',   'RSVP Status'),
    ('requests', 'event_type',   'guest_count', 'bar', 'Expected Guests per Pending Request'),
]


def _build_chart(idx, ds, group_key, measure, chart, title):
    """Group records (hash map) -> sort slices (Merge Sort) -> chart data."""
    records = _load_dataset(ds)
    totals = {}
    for r in records:
        label = str(r.get(group_key, '') or 'Unknown')
        try:
            add = 1 if measure == 'count' else float(r.get(measure, 0) or 0)
        except (TypeError, ValueError):
            add = 0
        totals[label] = totals.get(label, 0) + add
    slices = [{'label': k, 'value': v} for k, v in totals.items()]
    slices, cmp_, moves = merge_sort(slices, key='value', reverse=True)
    grand = sum(x['value'] for x in slices) or 1
    for x in slices:
        x['percent'] = round(x['value'] * 100.0 / grand, 1)
    return {'id': idx, 'title': title, 'chart': chart, 'is_money': measure == 'budget',
            'slices': slices, 'total': grand if slices else 0, 'n': len(records),
            'cmp': cmp_, 'moves': moves}


@app.route('/data-lab/search', methods=['POST'])
def data_lab_search():
    ds = _lab_ds(request.form.get('dataset'))
    field = _lab_search_field(ds, request.form.get('field'))
    value = request.form.get('value', '').strip()
    records = _load_dataset(ds)
    ctx = dict(ds=ds, field=field, result_tab='search', form=request.form)
    if not records:
        flash("This dataset is empty. Load sample data first.", "warning")
        return render_template('data_lab.html', **_lab_ctx(**ctx))
    if not value:
        flash("Enter a value to search for.", "warning")
        return render_template('data_lab.html', **_lab_ctx(**ctx))
    numeric = field in SEARCH_DATASETS[ds]['numeric']
    if numeric:
        try:
            float(value.replace('$', '').replace('₹', '').replace(',', ''))
        except ValueError:
            flash(f"'{field}' is a numeric field - enter a number.", "error")
            return render_template('data_lab.html', **_lab_ctx(**ctx))

    # Linear search works on the data as it is stored (unsorted)
    l_item, l_idx, l_cmp, l_steps, l_us = linear_search_field(records, field, value)
    # Binary search needs sorted data: sort first with Merge Sort
    srt = run_sort('merge', records, field, False)
    b_item, b_idx, b_cmp, b_steps, b_us = binary_search_field(srt['sorted'], field, value)
    show = request.form.get('algo', 'both')
    ctx['search'] = {
        'value': value, 'field': field, 'n': len(records), 'show': show,
        'linear': {'found': l_item is not None, 'record': l_item, 'index': l_idx,
                   'comparisons': l_cmp, 'steps': l_steps, 'time_us': l_us},
        'binary': {'found': b_item is not None, 'record': b_item, 'index': b_idx,
                   'comparisons': b_cmp, 'steps': b_steps, 'time_us': b_us,
                   'sort_cmp': srt['comparisons'], 'sort_us': srt['time_us']},
    }
    return render_template('data_lab.html', **_lab_ctx(**ctx))


@app.route('/data-lab/sort', methods=['POST'])
def data_lab_sort():
    ds = _lab_sort_ds(request.form.get('dataset'))
    field = _lab_sort_field(ds, request.form.get('field'))
    algo = request.form.get('algo', 'merge')
    reverse = (request.form.get('order', 'asc') == 'desc')
    scale = request.form.get('scale', 'actual')
    records = _load_dataset(ds)
    ctx = dict(ds=ds, field=field, result_tab='sort', form=request.form)
    if not records:
        flash("This dataset is empty. Load sample data first.", "warning")
        return render_template('data_lab.html', **_lab_ctx(**ctx))

    data, scaled = records, False
    if scale in ('100', '500', '1000'):
        data, scaled = _synthetic(records, SORT_DATASETS[ds]['fields'], int(scale)), True

    chosen = run_sort(algo if algo in SORT_ALGORITHMS else 'merge', data, field, reverse)
    table = compare_all_sorts(data, field, reverse)
    fastest = min(table, key=lambda r: r['time_us'])['name']
    ctx['sort'] = {
        'field': field, 'reverse': reverse, 'n': len(data), 'scaled': scaled,
        'chosen': {k: chosen[k] for k in ('name', 'complexity', 'op_label', 'comparisons', 'ops', 'time_us')},
        'before': data[:12], 'after': chosen['sorted'][:12], 'truncated': len(data) > 12,
        'table': table, 'fastest': fastest
    }
    return render_template('data_lab.html', **_lab_ctx(**ctx))


@app.route('/data-lab/workflow', methods=['POST'])
def data_lab_workflow():
    ds = _lab_ds(request.form.get('dataset'))
    cfg = DATASETS[ds]
    if not cfg['numeric']:
        ds = 'bookings'
        cfg = DATASETS[ds]
    num_key = request.form.get('field')
    if num_key not in cfg['numeric']:
        num_key = cfg['numeric'][-1]
    ctx = dict(ds=ds, field=num_key, result_tab='workflow', form=request.form)
    records = _load_dataset(ds)
    if not records:
        flash("This dataset is empty. Load sample data first.", "warning")
        return render_template('data_lab.html', **_lab_ctx(**ctx))

    # optional demo: add messy rows so the validation step has something to clean
    if request.form.get('dirty') == '1':
        first = dict(records[0])
        missing = dict(records[0]); missing[cfg['id']] = 'TEST-MISSING'; missing[num_key] = ''
        records = records + [first, missing]

    try:
        top_n = int(request.form.get('top_n', '5') or 5)
    except ValueError:
        top_n = 5
    result = run_analysis_workflow(records, num_key, cfg['id'],
                                   request.form.get('lookup', '').strip(),
                                   request.form.get('low', '').strip(),
                                   request.form.get('high', '').strip(), top_n)
    result['num_key'] = num_key
    result['id_key'] = cfg['id']
    ctx['workflow'] = result
    return render_template('data_lab.html', **_lab_ctx(**ctx))


@app.route('/data-lab/heap', methods=['POST'])
def data_lab_heap():
    ds = _lab_heap_ds(request.form.get('dataset'))
    field = _lab_heap_field(ds, request.form.get('field'))
    kind = request.form.get('kind', 'max')
    ctx = dict(ds=ds, field=field, result_tab='heap', form=request.form)
    records = _load_dataset(ds)
    if not records:
        flash("This dataset is empty. Load sample data first.", "warning")
        return render_template('data_lab.html', **_lab_ctx(**ctx))
    demo = heap_demo(records, field, is_max=(kind == 'max'), k=len(records), process_all=True)
    demo['field'] = field
    demo['mode'] = 'all'
    demo['n'] = len(records)
    ctx['heap'] = demo
    return render_template('data_lab.html', **_lab_ctx(**ctx))


# ==============================================================================
# ROUTE 12: ACTIVITY SELECTION LAB (PHASE 3)
# ==============================================================================
def _get_greedy_default_ctx():
    """Build the activity-selection context from the live booking queue."""
    requests = booking_queue.to_list()
    return {
        'activity_result': activity_selection(requests),
        'all_requests': requests,
    }


@app.route('/greedy')
def greedy_view():
    ctx = _get_greedy_default_ctx()
    return render_template('greedy.html', **ctx)


@app.route('/greedy/activity', methods=['POST'])
def greedy_activity():
    # Allow adding a custom booking request directly from the Greedy Lab form
    client_name = request.form.get('client_name', '').strip()
    event_date = request.form.get('event_date', '').strip()
    duration_days = request.form.get('duration_days', '').strip()
    event_type = request.form.get('event_type', 'Custom Wedding Celebration').strip()

    ctx = _get_greedy_default_ctx()

    if client_name and event_date:
        try:
            dur = max(1, int(duration_days)) if duration_days.isdigit() else 1
        except Exception:
            dur = 1

        try:
            dt_start = datetime.strptime(event_date, "%Y-%m-%d")
            dt_end = dt_start + timedelta(days=dur)
            end_date = dt_end.strftime("%Y-%m-%d")
        except Exception:
            end_date = event_date

        req_id = f"REQ-{100 + booking_queue.size() + len(approved_bookings) + 1}"
        new_req = {
            'request_id': req_id,
            'client_name': client_name,
            'event_type': event_type,
            'event_date': event_date,
            'duration_days': dur,
            'end_date': end_date,
            'guest_count': 100,
            'special_request': 'Scheduled via Greedy Lab',
            'submitted_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        booking_queue.enqueue(new_req)
        undo_stack.push(
            action_type="ENQUEUE_BOOKING",
            entity="booking",
            payload=new_req,
            description=f"Enqueued booking request '{req_id}' for {client_name} via Greedy Lab"
        )
        flash(f"✨ Custom booking request '{req_id}' ({client_name}, {event_date} to {end_date}) added to queue.", "success")
    elif client_name and not event_date:
        flash("Planned event date is required when adding a new booking request.", "error")
        return render_template('greedy.html', **ctx)

    # Re-evaluate activity selection on the updated queue
    requests = booking_queue.to_list()
    ctx['all_requests'] = requests
    ctx['activity_result'] = activity_selection(requests)
    flash(
        f"Activity Selection evaluated: {ctx['activity_result']['total_scheduled']} out of "
        f"{ctx['activity_result']['total_requested']} bookings greedily scheduled without conflict.",
        "success"
    )
    return render_template('greedy.html', **ctx)


# ==============================================================================
# ROUTE 10: COURSE LEARNING OUTCOME (CLO) SYLLABUS MAP
# ==============================================================================
@app.route('/concept-map')
def concept_map_view():
    return render_template('concept_map.html')


# ==============================================================================
# APPLICATION ENTRYPOINT
# ==============================================================================
if __name__ == '__main__':
    # Run development server
    port = int(os.environ.get('PORT', 5500))
    print(f"Starting EventAura - Event and Wedding Management on port {port}...")
    app.run(host='0.0.0.0', port=port, debug=True)
