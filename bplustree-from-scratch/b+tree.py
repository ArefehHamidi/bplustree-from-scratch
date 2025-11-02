class BPlusTree:
    class Node:
        def __init__(self, max_degree):
            self.max_degree = max_degree
            self.keys = []
            self.values = []
            self.children = []
            self.leaf = True
            self.parent = None

        def is_full(self):
            return len(self.keys) >= self.max_degree

        def split(self):

            split_index = -(-len(self.values) // 2)
            new_node = BPlusTree.Node(self.max_degree)

            # به نود جدید، نصف بیشتر مقادیر و کلیدها را انتقال می‌دهیم:
            new_node.values = self.values[split_index:]
            new_node.keys = self.keys[split_index:]
            new_node.children = self.children[split_index:] if not self.leaf else []
            
            # اگر نود برگ نیست، اولین کلید نود جدید را به عنوان کلید promotion استفاده نمی‌کنیم
            if not self.leaf:
                promoted_key = new_node.keys.pop(0)
            else:
                promoted_key = new_node.keys[0]

            # کلیدها، مقادیر، و فرزندان نود کنونی را به روز می‌کنیم:
            self.keys = self.keys[:split_index]
            self.values = self.values[:split_index]
            if not self.leaf:
                self.children = self.children[:split_index + 1]

            # والدین فرزندان جدید را به روز می‌کنیم:
            new_node.leaf = self.leaf
            new_node.parent = self.parent
            for child in new_node.children:
                child.parent = new_node

            # بازگرداندن نود جدید و کلید ارتقاء یافته
            return new_node, promoted_key
        def insert_non_full(self, key, value):
            if self.leaf:
                insertion_index = self._find_insertion_index(key)
                self.keys.insert(insertion_index, key)
                self.values.insert(insertion_index, value)
            else:
                insertion_index = self._find_insertion_index(key)
                child = self.children[insertion_index]
                if child.is_full():
                    new_node, new_key = child.split()
                    self.keys.insert(insertion_index, new_key)
                    self.children.insert(insertion_index + 1, new_node)
                    child.parent = self
                    new_node.parent = self
                    if key < new_key:
                        child.insert_non_full(key, value)
                    else:
                        new_node.insert_non_full(key, value)
                else:
                    child.insert_non_full(key, value)

        def _find_insertion_index(self, key):
            index = 0
            while index < len(self.keys) and self.keys[index] < key:
                index += 1
            return index

    def __init__(self, order):
        self.root = BPlusTree.Node(order - 1)
        self.max_degree = order - 1

    def insert(self, key, value):
        root = self.root
        if root.is_full():
            new_node, middle_key = root.split()
            new_root = BPlusTree.Node(self.max_degree)
            new_root.keys = [middle_key]
            new_root.children = [root, new_node]
            new_root.leaf = False
            root.parent = new_root
            new_node.parent = new_root
            self.root = new_root
            if key < middle_key:
                root.insert_non_full(key, value)
            else:
                new_node.insert_non_full(key, value)
        else:
            root.insert_non_full(key, value)

    def get_tree_levels(self):
        levels = {}
        def _get_levels(node, level):
            if not node:
                return
            if level not in levels:
                levels[level] = []
            levels[level].append(node.keys)
            for child in (node.children if not node.leaf else [None]):
                _get_levels(child, level + 1)

        _get_levels(self.root, 0)
        return levels
    
    
    def print_tree(self):
        levels = self.get_tree_levels()
        for level_number, level_nodes in sorted(levels.items()):
            print(f"Level {level_number}: {level_nodes}")


if __name__ == "__main__":
    order = int(input("Enter B+ tree order: "))
    bpt = BPlusTree(order)

    while True:
        raw_input = input("Enter key and value separated by a space (or 'exit' to quit): ")
        if raw_input.lower() == 'exit':
            break
        try:
            key_str, value = raw_input.split()
            key = int(key_str)
            bpt.insert(key, value)
            bpt.print_tree()
        except ValueError:
            print("Invalid input. Please make sure to enter a key and a value separated by a space.")