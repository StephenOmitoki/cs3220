from abc import ABC, abstractmethod


# SUBSYSTEM 1: Find an event and its ticket price.
class EventCatalog:
    def __init__(self):
        self.events = {
            "Concert": 35.00,
            "Workshop": 20.00
        }

    def find_event(self, event_name):
        return self.events.get(event_name)


# SUBSYSTEM 2: Reserve and retrieve tickets.
class TicketInventory:
    def __init__(self, records):
        self.records = records

    def reserve_ticket(self, event_name, customer):
        # This example gives each event five tickets.
        reserved = 0

        for ticket in self.records.values():
            if ticket["event"] == event_name:
                reserved += 1

        if reserved >= 5:
            raise ValueError("This event is sold out.")

        ticket_id = f"T{len(self.records) + 1:03d}"

        self.records[ticket_id] = {
            "event": event_name,
            "customer": customer,
            "checked_in": False
        }

        return ticket_id

    def get_ticket(self, ticket_id):
        return self.records.get(ticket_id)


# SUBSYSTEM 3: Simulate a payment for the assignment.
class PaymentSystem:
    def process_payment(self, amount):
        return f"Payment of ${amount:.2f} accepted."


# SUBSYSTEM 4: Validate a ticket and register attendance.
class TicketValidation:
    def validate_ticket(self, ticket):
        if ticket is None:
            raise ValueError("Ticket ID does not exist.")

        if ticket["checked_in"]:
            raise ValueError("This ticket has already been used.")

        ticket["checked_in"] = True


# SUBSYSTEM 5: Prepare a confirmation for the attendee.
class NotificationSystem:
    def send_confirmation(self, ticket):
        customer = ticket["customer"]
        event = ticket["event"]
        return f"Check-in confirmed for {customer}. Welcome to {event}!"


# FACADE 1: One method coordinates catalog, inventory, and payment.
class TicketPurchaseFacade:
    def __init__(self, catalog, inventory, payment):
        self.catalog = catalog
        self.inventory = inventory
        self.payment = payment

    def purchase_ticket(self, event_name, customer):
        event_name = event_name.strip().title()
        customer = customer.strip()

        if customer == "":
            raise ValueError("Enter the customer's name.")

        price = self.catalog.find_event(event_name)

        if price is None:
            raise ValueError("Event not found.")

        ticket_id = self.inventory.reserve_ticket(event_name, customer)
        payment_message = self.payment.process_payment(price)

        return (
            f"{payment_message}\n"
            f"Purchase confirmed for {customer}.\n"
            f"Event: {event_name}\n"
            f"Ticket ID: {ticket_id}"
        )


# FACADE 2: One method coordinates inventory, validation, and notification.
class EventCheckInFacade:
    def __init__(self, inventory, validation, notification):
        self.inventory = inventory
        self.validation = validation
        self.notification = notification

    def check_in(self, ticket_id):
        ticket_id = ticket_id.strip().upper()
        ticket = self.inventory.get_ticket(ticket_id)

        self.validation.validate_ticket(ticket)
        return self.notification.send_confirmation(ticket)


# FACTORY METHOD INTERFACE
class ServiceFactory(ABC):
    @abstractmethod
    def create_facade(self, records):
        pass


# CONCRETE FACTORY 1: Assemble the purchasing service.
class TicketPurchaseFactory(ServiceFactory):
    def create_facade(self, records):
        catalog = EventCatalog()
        inventory = TicketInventory(records)
        payment = PaymentSystem()

        return TicketPurchaseFacade(catalog, inventory, payment)


# CONCRETE FACTORY 2: Assemble the check-in service.
class EventCheckInFactory(ServiceFactory):
    def create_facade(self, records):
        inventory = TicketInventory(records)
        validation = TicketValidation()
        notification = NotificationSystem()

        return EventCheckInFacade(inventory, validation, notification)


# CLIENT: Requests the two services from their factories.
class Client:
    def __init__(self):
        records = {}

        self.purchase_service = TicketPurchaseFactory().create_facade(records)
        self.check_in_service = EventCheckInFactory().create_facade(records)

    def run(self):
        while True:
            print("\nONLINE EVENT MANAGEMENT")
            print("1. Purchase a ticket")
            print("2. Check in")
            print("3. Exit")

            choice = input("Choose an option: ").strip()

            try:
                if choice == "1":
                    print("Available events: Concert ($35), Workshop ($20)")
                    event = input("Event name: ")
                    customer = input("Customer name: ")

                    result = self.purchase_service.purchase_ticket(
                        event, customer
                    )
                    print(result)

                elif choice == "2":
                    ticket_id = input("Enter ticket ID: ")
                    result = self.check_in_service.check_in(ticket_id)
                    print(result)

                elif choice == "3":
                    break

                else:
                    print("Please choose 1, 2, or 3.")

            except ValueError as error:
                print(error)


if __name__ == "__main__":
    client = Client()
    client.run()