from abc import ABC, abstractmethod


# COMPONENT: Common interface for employees and departments.
class CompanyNode(ABC):
    @abstractmethod
    def getTotalSalary(self):
        pass

    @abstractmethod
    def doOperation(self, task):
        pass


# LEAF: An employee has a salary and performs an assigned task.
class Employee(CompanyNode):
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def getTotalSalary(self):
        return self.salary

    def doOperation(self, task):
        return [f"{self.name} is assigned to: {task}"]


# COMPOSITE: A department can contain employees or departments.
class Department(CompanyNode):
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, child):
        self.children.append(child)

    def getTotalSalary(self):
        total = 0

        for child in self.children:
            # An employee returns one salary.
            # A department calculates the total of its own children.
            total += child.getTotalSalary()

        return total

    def doOperation(self, task):
        assignments = []

        for child in self.children:
            # Each child returns a list of employee assignments.
            assignments.extend(child.doOperation(task))

        return assignments


def create_company():
    company = Department("Company")
    it = Department("IT Department")
    support = Department("Support Team")

    nia = Employee("Nia", 50000)
    alex = Employee("Alex", 60000)
    robin = Employee("Robin", 65000)

    support.add(nia)
    it.add(support)
    it.add(alex)
    company.add(it)
    company.add(robin)

    # These choices let the client test a company, department,
    # team, or single employee using the same operations.
    return {
        "Company": company,
        "IT Department": it,
        "Support Team": support,
        "Nia": nia,
        "Alex": alex,
        "Robin": robin
    }


if __name__ == "__main__":
    nodes = create_company()

    for name in ["Nia", "IT Department", "Company"]:
        node = nodes[name]

        print(f"\nSelected: {name}")
        print(f"Total salary: ${node.getTotalSalary():,.2f}")

        for assignment in node.doOperation("Review the weekly report"):
            print(assignment)