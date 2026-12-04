from abc import ABC, abstractmethod


# IMPLEMENTATION INTERFACE
class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, name, amount):
        pass


# THREE CONCRETE PAYMENT METHODS
class BankTransfer(PaymentProcessor):
    def process_payment(self, name, amount):
        return f"Bank transfer: ${amount:,.2f} paid to {name}."


class Cheque(PaymentProcessor):
    def process_payment(self, name, amount):
        return f"Cheque: ${amount:,.2f} issued to {name}."


class DigitalWallet(PaymentProcessor):
    def process_payment(self, name, amount):
        return f"Digital wallet: ${amount:,.2f} sent to {name}."


# FACTORY METHOD: Each concrete factory creates a payment processor.
class PaymentFactory(ABC):
    @abstractmethod
    def create_processor(self):
        pass


class BankTransferFactory(PaymentFactory):
    def create_processor(self):
        return BankTransfer()


class ChequeFactory(PaymentFactory):
    def create_processor(self):
        return Cheque()


class DigitalWalletFactory(PaymentFactory):
    def create_processor(self):
        return DigitalWallet()


# ABSTRACTION: Every employee has a payment processor.
class Employee(ABC):
    def __init__(self, name, processor):
        self.name = name
        self.processor = processor

    @abstractmethod
    def calculate_salary(self):
        pass

    def ProcessPayment(self):
        amount = self.calculate_salary()

        # This is the bridge. Delegate payment to the selected processor.
        return self.processor.process_payment(self.name, amount)


# REFINED ABSTRACTION 1: A fixed monthly salary.
class SalariedEmployee(Employee):
    def __init__(self, name, processor, monthly_salary):
        super().__init__(name, processor)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


# REFINED ABSTRACTION 2: Hours multiplied by hourly rate.
class HourlyEmployee(Employee):
    def __init__(self, name, processor, hours, hourly_rate):
        super().__init__(name, processor)
        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours * self.hourly_rate


# REFINED ABSTRACTION 3: Add the amounts for completed deliverables.
class Contractor(Employee):
    def __init__(self, name, processor, deliverable_amounts):
        super().__init__(name, processor)
        self.deliverable_amounts = deliverable_amounts

    def calculate_salary(self):
        return sum(self.deliverable_amounts)


class PayrollApp:
    def __init__(self):
        # Available payment methods are stored as an application attribute.
        self.available_payment_methods = {
            "Bank transfer": BankTransferFactory(),
            "Cheque": ChequeFactory(),
            "Digital wallet": DigitalWalletFactory()
        }

    def get_processor(self, method):
        factory = self.available_payment_methods[method]
        return factory.create_processor()


if __name__ == "__main__":
    app = PayrollApp()

    # The three pairings requested in the assignment.
    employees = [
        SalariedEmployee("Ari", app.get_processor("Bank transfer"), 4000),
        HourlyEmployee("Sam", app.get_processor("Cheque"), 20, 25),
        Contractor("Jo", app.get_processor("Digital wallet"), [300, 450])
    ]

    for employee in employees:
        print(employee.ProcessPayment())