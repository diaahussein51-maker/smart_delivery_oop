import copy


# ==============================
# 1. DeliveryAddress Class
# ==============================

class DeliveryAddress:

    def __init__(self, city, street, buildingNumber):
        self.city = city
        self.street = street
        self.buildingNumber = buildingNumber

    def GetFullAddress(self):
        return f"{self.buildingNumber} {self.street}, {self.city}"


# ==============================
# 2. Shipment Class
# ==============================

class Shipment:

    def __init__(self, trackingCode, description, weight,
                 deliveryFee, destination):

        self._trackingCode = trackingCode
        self._description = ""
        self.description = description
        self._weight = 0
        self.weight = weight
        self._deliveryFee = deliveryFee
        self.destination = destination

    # TrackingCode: Read Only
    @property
    def trackingCode(self):
        return self._trackingCode

    # Description: Read / Write with validation
    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if isinstance(value, str) and value.strip():
            self._description = value
        else:
            print("Invalid Description!")

    # Weight: Read / Write with validation
    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if isinstance(value, (int, float)) and value > 0:
            self._weight = value
        else:
            print("Invalid Weight!")

    # DeliveryFee: Public Getter
    @property
    def deliveryFee(self):
        return self._deliveryFee

    # EstimatedCost: Calculated Property
    @property
    def estimatedCost(self):
        return self._deliveryFee + (self._weight * 5)

    # Update Delivery Fee
    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self._deliveryFee = newFee
        else:
            print("Invalid Delivery Fee!")

    # Print Shipment Information
    def PrintShipment(self):

        print("---Shipment Information---")
        print("Tracking Code:", self.trackingCode)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.deliveryFee, "EGP")
        print("Destination:", self.destination.GetFullAddress())
        print("Estimated Cost:", self.estimatedCost, "EGP")


# ==============================
# 3. DeliveryCenter Class
# ==============================

class DeliveryCenter:

    def __init__(self):
        self.__shipments = [None] * 10

    # Indexer Getter
    def __getitem__(self, index):

        if 0 <= index < 10:
            return self.__shipments[index]

        return None

    # Indexer Setter
    def __setitem__(self, index, shipment):

        if 0 <= index < 10:
            self.__shipments[index] = shipment

    # Add Shipment
    def AddShipment(self, shipment):

        for i in range(10):

            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False


# ==============================
# 4. Main Program
# ==============================

def main():

    center = DeliveryCenter()

    # Read Three Shipments
    for i in range(3):

        print(f"\nEnter Shipment {i + 1} Data")

        trackingCode = input("Tracking Code: ")
        description = input("Description: ")
        weight = float(input("Weight: "))
        deliveryFee = float(input("Delivery Fee: "))

        city = input("City: ")
        street = input("Street: ")
        buildingNumber = int(input("Building Number: "))

        address = DeliveryAddress(
            city, street, buildingNumber
        )

        shipment = Shipment(
            trackingCode,
            description,
            weight,
            deliveryFee,
            address
        )

        if center.AddShipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery Center is full!")

    # Print All Shipments Using Indexer
    print("\n--- All Shipments ---")

    for i in range(3):

        shipment = center[i]

        if shipment is not None:
            shipment.PrintShipment()

    # Search By Tracking Code
    searchCode = input(
        "\nEnter a tracking code to search: "
    )

    found = False

    for i in range(10):

        shipment = center[i]

        if shipment is not None:

            if shipment.trackingCode == searchCode:

                print(
                    "Shipment found:",
                    shipment.trackingCode,
                    "-",
                    shipment.description
                )

                found = True
                break

    if not found:
        print("Shipment not found.")

    # Demonstrate DeliveryAddress Copy Behavior
    print("\n--- Address Copy Demonstration ---")

    originalAddress = DeliveryAddress(
        "Cairo", "Tahrir Street", 15
    )

    copiedAddress = copy.copy(originalAddress)

    copiedAddress.city = "QENA"
    copiedAddress.street = "Republic Street"
    copiedAddress.buildingNumber = 20

    print("Original Address:")
    print(originalAddress.GetFullAddress())

    print("Copied Address:")
    print(copiedAddress.GetFullAddress())


if __name__ == "__main__":
    main()