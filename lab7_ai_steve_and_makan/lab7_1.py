# lab7_1.py
import sys
from collections import deque

METHODS = ["Basic", "MRV", "MRV + Degree", "LCV"]


# Each person is a variable. Each chair is a possible value.
class CSP:
    def __init__(self):
        self.variables = ["A", "B", "C", "D", "E"]
        self.domains = {}
        self.neighbors = {}
        self.nassigns = 0

        for person in self.variables:
            self.domains[person] = [1, 2, 3, 4, 5, 6]
            self.neighbors[person] = []

            for other in self.variables:
                if other != person:
                    self.neighbors[person].append(other)

    def restricted_pair(self, first, second):
        if first == "B":
            return second in ["A", "C", "E"]
        if second == "B":
            return first in ["A", "C", "E"]
        return False

    def allowed(self, first, chair1, second, chair2):
        if chair1 == chair2:
            return False

        if self.restricted_pair(first, second):
            distance = abs(chair1 - chair2)

            # Chairs 1 and 6 are also beside each other.
            if distance == 1 or distance == 5:
                return False

        return True

    def legal_chairs(self, person, assignment):
        chairs = []

        for chair in self.domains[person]:
            legal = True

            for other in assignment:
                if not self.allowed(person, chair, other, assignment[other]):
                    legal = False
                    break

            if legal:
                chairs.append(chair)

        return chairs


# AC-3 keeps a chair if the other person has at least one supporting chair.
def ac3(csp):
    domains = {}
    queue = deque()

    for person in csp.variables:
        domains[person] = csp.domains[person].copy()

        for other in csp.neighbors[person]:
            queue.append((person, other))

    while queue:
        first, second = queue.popleft()
        changed = False

        for chair1 in domains[first].copy():
            supported = False

            for chair2 in domains[second]:
                if csp.allowed(first, chair1, second, chair2):
                    supported = True
                    break

            if not supported:
                domains[first].remove(chair1)
                changed = True

        if changed:
            for other in csp.neighbors[first]:
                if other != second:
                    queue.append((other, first))

    return domains


def choose_person(csp, assignment, method):
    best_person = None
    best_count = 7
    best_degree = -1

    for person in csp.variables:
        if person in assignment:
            continue

        # Basic and LCV both use alphabetical person order.
        if method == "Basic" or method == "LCV":
            return person

        count = len(csp.legal_chairs(person, assignment))
        degree = 0

        if method == "MRV + Degree":
            for other in csp.neighbors[person]:
                if other not in assignment:
                    degree += 1

        if count < best_count or (count == best_count and degree > best_degree):
            best_person = person
            best_count = count
            best_degree = degree

    return best_person


def order_chairs(csp, person, assignment, method):
    chairs = csp.legal_chairs(person, assignment)

    if method != "LCV":
        return chairs

    scores = []

    for chair in chairs:
        removed = 0

        for other in csp.neighbors[person]:
            if other not in assignment:
                for choice in csp.legal_chairs(other, assignment):
                    if not csp.allowed(person, chair, other, choice):
                        removed += 1

        scores.append((removed, chair))

    # Lowest number of lost choices first. A tie goes to the smaller chair.
    scores.sort()

    ordered = []
    for removed, chair in scores:
        ordered.append(chair)

    return ordered


def backtrack(csp, assignment, method, steps):
    if len(assignment) == len(csp.variables):
        return True

    person = choose_person(csp, assignment, method)

    for chair in order_chairs(csp, person, assignment, method):
        assignment[person] = chair
        csp.nassigns += 1
        steps.append((f"Seat {person} in chair {chair}.", assignment.copy()))

        if backtrack(csp, assignment, method, steps):
            return True

        # A later person could not be seated. Undo this placement.
        del assignment[person]
        steps.append((f"Remove {person} from chair {chair}.", assignment.copy()))

    return False


def make_graph(csp):
    from pyvis.network import Network

    graph = Network(height="300px", width="100%", cdn_resources="in_line")

    for person in csp.variables:
        graph.add_node(person, label=person)

    for first in csp.variables:
        for second in csp.neighbors[first]:
            if first < second:  # Draw each pair only once.
                if csp.restricted_pair(first, second):
                    graph.add_edge(first, second, color="red", width=4)
                else:
                    graph.add_edge(first, second, color="gray")

    return graph


def solve_dinner(method):
    csp = CSP()
    assignment = {}
    steps = [("All six chairs are empty.", {})]

    solved = backtrack(csp, assignment, method, steps)

    return solved, assignment, csp.nassigns, steps


def main():
    csp = CSP()

    print("TASK 1 - DINNER ACCOMMODATION")
    print("Variables:", csp.variables)
    print("Different chairs for everyone. B cannot sit beside A, C or E.")

    after = ac3(csp)
    print("\nDomains before and after AC-3")

    for person in csp.variables:
        print(person, csp.domains[person], "->", after[person])

    for method in METHODS:
        solved, seating, count, steps = solve_dinner(method)

        print("\nMethod:", method)
        for message, state in steps:
            print(message)

        if solved:
            print("Final assignment:", seating)

        print("Placements:", count)

    if "--graph" in sys.argv:
        make_graph(csp).write_html("dinner_graph.html", open_browser=False)
        print("\nGraph saved to dinner_graph.html")


if __name__ == "__main__":
    main()