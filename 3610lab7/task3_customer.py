from abc import ABC, abstractmethod


# PRODUCT: Both builders produce a Customer.
class Customer:
    def __init__(self):
        self.firstName = ""
        self.middleName = ""
        self.lastName = ""
        self.primaryEmail = ""
        self.secondaryEmail = ""
        self.primaryMobileNumber = ""
        self.secondaryMobileNumber = ""


# Fields are listed in the order required by the assignment.
WEB_FIELDS = [
    ("firstName", "First name"),
    ("middleName", "Middle name"),
    ("lastName", "Last name"),
    ("primaryEmail", "Primary email"),
    ("secondaryEmail", "Secondary email"),
    ("primaryMobileNumber", "Primary mobile number"),
    ("secondaryMobileNumber", "Secondary mobile number")
]

MOBILE_FIELDS = [
    ("firstName", "First name"),
    ("lastName", "Last name"),
    ("primaryEmail", "Primary email"),
    ("primaryMobileNumber", "Primary mobile number")
]

REQUIRED_FIELDS = [
    "firstName",
    "lastName",
    "primaryEmail",
    "primaryMobileNumber"
]


# BUILDER: Contains the steps shared by both forms.
class CustomerBuilder(ABC):
    def reset(self):
        self.customer = Customer()

    @abstractmethod
    def get_fields(self):
        """Return the fields displayed on this form."""
        pass

    def set_first_name(self, value):
        self.customer.firstName = value.strip()

    def set_last_name(self, value):
        self.customer.lastName = value.strip()

    def set_primary_email(self, value):
        self.customer.primaryEmail = value.strip()

    def set_primary_mobile(self, value):
        self.customer.primaryMobileNumber = value.strip()

    # These three steps are optional.
    # The web builder overrides them. The mobile builder skips them.
    def set_middle_name(self, value):
        pass

    def set_secondary_email(self, value):
        pass

    def set_secondary_mobile(self, value):
        pass

    def get_customer(self):
        for field, label in MOBILE_FIELDS:
            if getattr(self.customer, field) == "":
                raise ValueError(f"{label} is required.")

        return self.customer


# CONCRETE BUILDER 1: Uses all seven fields.
class WebAppBuilder(CustomerBuilder):
    def get_fields(self):
        return WEB_FIELDS

    def set_middle_name(self, value):
        self.customer.middleName = value.strip()

    def set_secondary_email(self, value):
        self.customer.secondaryEmail = value.strip()

    def set_secondary_mobile(self, value):
        self.customer.secondaryMobileNumber = value.strip()


# CONCRETE BUILDER 2: Uses the four required fields.
class MobileAppBuilder(CustomerBuilder):
    def get_fields(self):
        return MOBILE_FIELDS


# DIRECTOR: Controls the order in which the customer is assembled.
class Director:
    def build_customer(self, builder, values):
        builder.reset()

        builder.set_first_name(values.get("firstName", ""))
        builder.set_middle_name(values.get("middleName", ""))
        builder.set_last_name(values.get("lastName", ""))
        builder.set_primary_email(values.get("primaryEmail", ""))
        builder.set_secondary_email(values.get("secondaryEmail", ""))
        builder.set_primary_mobile(values.get("primaryMobileNumber", ""))
        builder.set_secondary_mobile(values.get("secondaryMobileNumber", ""))

        return builder.get_customer()


# CLIENT: Choose a builder, collect input, and display the result.
if __name__ == "__main__":
    print("1. Web customer form")
    print("2. Mobile customer form")
    choice = input("Choose 1 or 2: ").strip()

    while choice not in ("1", "2"):
        choice = input("Please enter 1 or 2: ").strip()

    if choice == "1":
        builder = WebAppBuilder()
    else:
        builder = MobileAppBuilder()

    values = {}

    for field, label in builder.get_fields():
        value = input(f"{label}: ").strip()

        while field in REQUIRED_FIELDS and value == "":
            value = input(f"{label} is required. Enter it here: ").strip()

        values[field] = value

    director = Director()
    customer = director.build_customer(builder, values)

    print("\nCustomer created")

    for field, label in builder.get_fields():
        # Example: getattr(customer, "firstName") reads customer.firstName.
        value = getattr(customer, field)
        print(f"{label}: {value}")