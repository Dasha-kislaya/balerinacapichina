import json

# Adjacency List

adjacency_data = [
    # Подцарство
    {'id': 1, 'name': 'Подцарство одноклеточные', 'parent_id': None},
    # Тип
    {'id': 2, 'name': 'Инфузории', 'parent_id': 1},
    {'id': 3, 'name': 'Споровики', 'parent_id': 1},
    {'id': 4, 'name': 'Саркожгутиконосцы', 'parent_id': 1},
    # Примеры инфузории
    {'id': 5, 'name': 'Инфузория туфелька', 'parent_id': 2},
    {'id': 6, 'name': 'Кругоресничная инфузория', 'parent_id': 2},
    {'id': 7, 'name': 'Сувойка', 'parent_id': 2},
    # Пример споровики
    {'id': 8, 'name': 'Малярийный плазмодий', 'parent_id': 3},
    # Пример саркодовые
    {'id': 9, 'name': 'Амёба обыкновенная', 'parent_id': 4},
    {'id': 10, 'name': 'Радиолярии', 'parent_id': 4},
    # Пример жгутиковые
    {'id': 11, 'name': 'Вольвокс', 'parent_id': 4},
    {'id': 12, 'name': 'Зеленая эвглена', 'parent_id': 4},
]


def get_full_paths(data):
    nodes = {item['id']: item for item in data}

    # Находим всех, кто является родителями, чтобы исключить их
    all_parent_ids = set()
    for item in data:
        if item['parent_id'] is not None:
            all_parent_ids.add(item['parent_id'])

    results = []

    for item in data:
        # Если элемент родитель — пропускаем
        if item['id'] in all_parent_ids:
            continue

        # Строим путь снизу вверх
        path = []
        current = item
        while current:
            path.append(current['name'])
            pid = current['parent_id']
            if pid is None:
                current = None
            else:
                current = nodes.get(pid)

        full_path_str = " -> ".join(reversed(path))
        results.append(full_path_str)

    return results


# Вывод первой структуры
print("Adjacency List ")
paths = get_full_paths(adjacency_data)
for p in paths:
    print(p)

print("\n")

# Nested Sets


nested_sets_data = [
    # Подцарство
    {'id': 1, 'name': 'Подцарство одноклеточные', 'left': 1, 'right': 24},

    # Инфузории
    {'id': 2, 'name': 'Инфузории', 'left': 2, 'right': 9},
    {'id': 5, 'name': 'Инфузория туфелька', 'left': 3, 'right': 4},
    {'id': 6, 'name': 'Кругоресничная инфузория', 'left': 5, 'right': 6},
    {'id': 7, 'name': 'Сувойка', 'left': 7, 'right': 8},

    # Споровики
    {'id': 3, 'name': 'Споровики', 'left': 10, 'right': 13},
    {'id': 8, 'name': 'Малярийный плазмодий', 'left': 11, 'right': 12},

    # Саркожгутиконосцы
    {'id': 4, 'name': 'Саркожгутиконосцы', 'left': 14, 'right': 23},
    {'id': 9, 'name': 'Амёба обыкновенная', 'left': 15, 'right': 16},
    {'id': 10, 'name': 'Радиолярии', 'left': 17, 'right': 18},
    {'id': 11, 'name': 'Вольвокс', 'left': 19, 'right': 20},
    {'id': 12, 'name': 'Зеленая эвглена', 'left': 21, 'right': 22},
]


def print_nested_paths(data):
    print("Nested Sets")

    data.sort(key=lambda x: x['left'])

    for node in data:
        # Ищем конечных детей(листья)
        is_leaf = (node['right'] - node['left'] == 1)

        # Выводим только конечных детей
        if not is_leaf:
            continue

        # Ищем всех родителей
        path_nodes = []
        for potential_ancestor in data:
            if potential_ancestor['left'] <= node['left'] and potential_ancestor['right'] >= node['right']:
                path_nodes.append(potential_ancestor)

        path_nodes.sort(key=lambda x: x['left'])

        names = [item['name'] for item in path_nodes]
        full_path_str = " -> ".join(names)

        print(full_path_str)


if __name__ == "__main__":
    print_nested_paths(nested_sets_data)

# Конвертация
def convert_adj_to_nested(data):
    """Adjacency List в Nested Sets )"""
    # Строим карту связи родителей и детей
    nodes = {item['id']: item.copy() for item in data}
    children_map = {}
    root = None

    for item in data:
        pid = item['parent_id']
        if pid is None:
            root = nodes[item['id']]
        else:
            if pid not in children_map:
                children_map[pid] = []
            children_map[pid].append(nodes[item['id']])

    # 2. Рекурсивно обходим дерево, расставляем left и right
    counter = 1
    result_list = []

    def traverse(node):
        nonlocal counter
        # Входим в узел и ставим Left
        node['left'] = counter
        counter += 1

        # Обходим детей
        if node['id'] in children_map:
            for child in children_map[node['id']]:
                traverse(child)

        # Выходим из узла и ставим Right
        node['right'] = counter
        counter += 1

        # Удаляем parent_id чтобы структура стала Nested Sets
        result_list.append(node)

    if root:
        traverse(root)

    # Сортируем по left для красоты
    result_list.sort(key=lambda x: x['left'])
    return result_list


def convert_nested_to_adj(data):
    """Преобразует Nested Sets в Adjacency List"""
    # 1. Создаем копию и сортируем по левой границе
    sorted_data = [item.copy() for item in data]
    sorted_data.sort(key=lambda x: x['left'])

    # 2. Используем стек для отслеживания текущих родителей
    stack = []

    for node in sorted_data:
        while stack and stack[-1]['right'] < node['left']:
            stack.pop()

        # на вершине стека прямой родитель
        if stack:
            node['parent_id'] = stack[-1]['id']
        else:
            node['parent_id'] = None

        # Добавляем текущий узел в стек, так как он может быть родителем для следующих
        stack.append(node)

        # Удаляем left/right, чтобы структура стала Adjacency List


    return sorted_data


# запускаем
if __name__ == "__main__":
    # Проверка исходных функций
    print("Исходные пути (Adjacency List)")
    paths = get_full_paths(adjacency_data)
    for p in paths:
        print(p)
    print()

    print("Исходные пути (Nested Sets)")
    print_nested_paths(nested_sets_data)
    print("\n" + "=" * 50 + "\n")

    # Проверяем конвертацию

    # Adjacency List -> Nested Sets
    print("--- КОНВЕРТАЦИЯ: Adjacency List -> Nested Sets ---")
    new_nested = convert_adj_to_nested(adjacency_data)

    print(f"{'ID':<4} {'Name':<25} {'L':<4} {'R':<4}")
    for item in new_nested:
        print(f"{item['id']:<4} {item['name']:<25} {item['left']:<4} {item['right']:<4}")

    print("\n")

    # Nested Sets -> Adjacency List
    print("--- КОНВЕРТАЦИЯ: Nested Sets -> Adjacency ---")
    new_adj = convert_nested_to_adj(nested_sets_data)

    print(f"{'ID':<4} {'Name':<25} {'ParentID'}")
    for item in new_adj:
        pid = item['parent_id'] if item['parent_id'] is not None else "None"
        print(f"{item['id']:<4} {item['name']:<25} {pid}")