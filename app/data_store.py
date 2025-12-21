costs_list = [

]


def generate_new_id():
    if len(costs_list) == 0:
        return 1
    return max(item["id"] for item in costs_list) + 1


class CostStore:
    def __init__(self):
        self.items = []
        self.next_id = 1

    def add(self, item):
        item["id"] = self.next_id
        self.next_id += 1
        self.items.append(item)
        return item

    def get_all(self):
        return self.items

    def find(self, cost_id):
        for item in self.items:
            if cost_id == item["id"]:
                return item
        return None

    def update(self, cost_id, data: dict):
        item = self.find(cost_id)
        if not item:
            return None
        for key, value in data.items():
            if value is not None:
                item[key] = value
        return item

    def delete(self, cost_id):
        item = self.find(cost_id)
        if item:
            self.items.remove(item)
            return True
        return False
