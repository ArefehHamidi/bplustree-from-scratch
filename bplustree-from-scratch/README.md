B+ Tree Implementation in Python

Author: Arefeh Hamidi
  
📘 Overview

This project provides a simple, educational implementation of a B+ Tree data structure in Python.
It supports insertion and tree visualization by levels. The code is fully interactive and runs in the console.

🚀 Features

Supports configurable tree order (user input)

Handles automatic node splitting

Maintains parent-child relationships correctly

Displays the tree structure level by level after each insertion

Easy to understand and modify for educational or testing purposes

🧩 How It Works

Each node can store up to max_degree keys.

When a node becomes full, it splits and promotes a key to the parent.

Leaf and internal node behavior is handled separately.

The tree dynamically grows upward as needed.

💻 Usage
Run the script
python bplustree.py

Example interaction
Enter B+ tree order: 4
Enter key and value separated by a space (or 'exit' to quit): 10 A
Level 0: [[10]]
Enter key and value separated by a space (or 'exit' to quit): 20 B
Level 0: [[10, 20]]
Enter key and value separated by a space (or 'exit' to quit): exit

🧠 Example Output
Level 0: [[20]]
Level 1: [[10], [20, 30, 40]]


Each Level shows the list of keys stored at that depth of the tree.

⚙️ File Structure
bplustree.py    # Main B+ Tree implementation and CLI

📚 Notes

This version focuses on insertion and visualization.

Deletion, search, and range queries can be added as extensions.

Ideal for learning how B+ Trees manage balanced indexing and node splitting.