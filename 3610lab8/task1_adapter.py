from abc import ABC, abstractmethod
import csv
import io
import json
import xml.etree.ElementTree as ET


# EXTERNAL SERVICES
# These classes represent the three APIs given in the assignment.
class TaxCalculator:
    def export_csv(self):
        return "month,tax\nApril,120\nMay,150"


class AccountingModule:
    def export_xml(self):
        return (
            "<accounts>"
            '<entry month="April" revenue="2500"/>'
            '<entry month="May" revenue="3100"/>'
            "</accounts>"
        )


class CreditAuthorizationService:
    def get_authorization(self):
        return '{"customer": "C101", "approved": true}'


# TARGET: The interface expected by the forecasting module.
class FinancialSource(ABC):
    @abstractmethod
    def get_json(self):
        pass


# OBJECT ADAPTER 1: Wrap the tax service and convert CSV to JSON.
class TaxAdapter(FinancialSource):
    def __init__(self, service):
        self.service = service

    def get_json(self):
        csv_text = self.service.export_csv()

        # DictReader uses the first line as the column names.
        rows = csv.DictReader(io.StringIO(csv_text))
        records = []

        for row in rows:
            records.append({
                "month": row["month"],
                "tax": int(row["tax"])
            })

        return json.dumps(records)


# OBJECT ADAPTER 2: Wrap the accounting service and convert XML to JSON.
class AccountingAdapter(FinancialSource):
    def __init__(self, service):
        self.service = service

    def get_json(self):
        xml_text = self.service.export_xml()
        root = ET.fromstring(xml_text)
        records = []

        for entry in root.findall("entry"):
            records.append({
                "month": entry.attrib["month"],
                "revenue": int(entry.attrib["revenue"])
            })

        return json.dumps(records)


# OBJECT ADAPTER 3: The data format already matches.
# The adapter gives the service the method name the client expects.
class CreditAdapter(FinancialSource):
    def __init__(self, service):
        self.service = service

    def get_json(self):
        return self.service.get_authorization()


class ForecastingModule:
    def collect(self, source):
        json_text = source.get_json()

        # Convert the JSON text into Python data for analysis.
        return json.loads(json_text)


def create_sources():
    return {
        "Tax calculator": TaxAdapter(TaxCalculator()),
        "Accounting module": AccountingAdapter(AccountingModule()),
        "Credit authorization": CreditAdapter(CreditAuthorizationService())
    }


if __name__ == "__main__":
    forecasting = ForecastingModule()

    for name, source in create_sources().items():
        print(f"\n{name}")
        data = forecasting.collect(source)
        print(json.dumps(data, indent=4))