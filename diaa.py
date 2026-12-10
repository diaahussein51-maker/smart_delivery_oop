
class DeliveryAddress:

    def __init__(self, city, street, buildingNumber):
        self.city = city
        self.street = street
        self.buildingNumber = buildingNumber

    def GetFullAddress(self):
        return f"{self.buildingNumber} {self.street}, {self.city}"


# =========================
# Shipment Class
# =========================

class Shipment:

    def __init__(self, trackingCode, description, weight,
                 deliveryFee, destination):

        self._trackingCode = trackingCode

        self._description = ""
        self.description = description

        self._weight = 0
        self.weight = weight

        self._deliveryFee = 0
        self.UpdateDeliveryFee(deliveryFee)

        self._destination = None
        self.destination = destination

    # TrackingCode: Read Only
    @property
    def trackingCode(self):
        return self._trackingCode

    # Description: Read / Write
    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if isinstance(value, str) and value.strip():
            self._description = value
        else:
            raise ValueError("Invalid Description!")

    # Weight: Read / Write
    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if isinstance(value, (int, float)) and value > 0:
            self._weight = value
        else:
            raise ValueError("Invalid Weight!")

    # DeliveryFee: Read Only
    @property
    def deliveryFee(self):
        return self._deliveryFee

    # Destination: Read / Write
    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if (isinstance(value, DeliveryAddress)
                and value.city.strip()
                and value.street.strip()):
            self._destination = value
        else:
            raise ValueError("Invalid Destination!")

    # EstimatedCost
    @property
    def estimatedCost(self):
        return self._deliveryFee + (self._weight * 5)

    # Update Delivery Fee
    def UpdateDeliveryFee(self, newFee):
        if isinstance(newFee, (int, float)) and newFee > 0:
            self._deliveryFee = newFee
        else:
            raise ValueError("Invalid Delivery Fee!")

    # Print Shipment
    def PrintShipment(self):

        print("Tracking Code:", self.trackingCode)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.deliveryFee, "EGP")


# =========================
# StandardShipment Class
# =========================

class StandardShipment(Shipment):

    def __init__(self, trackingCode, description, weight,
                 deliveryFee, destination):

        super().__init__(
            trackingCode,
            description,
            weight,
            deliveryFee,
            destination
        )

    def PrintShipment(self):

        print("\nStandard Shipment")
        super().PrintShipment()
        print("Estimated Cost:", self.estimatedCost, "EGP")


# =========================
# ExpressShipment Class
# =========================

class ExpressShipment(Shipment):

    def __init__(self, trackingCode, description, weight,
                 deliveryFee, destination, extraFee):

        super().__init__(
            trackingCode,
            description,
            weight,
            deliveryFee,
            destination
        )

        self._extraFee = 0
        self.extraFee = extraFee

    # ExtraFee: Read / Write
    @property
    def extraFee(self):
        return self._extraFee

    @extraFee.setter
    def extraFee(self, value):
        if isinstance(value, (int, float)) and value >= 0:
            self._extraFee = value
        else:
            raise ValueError("Invalid Extra Fee!")

    # Override EstimatedCost
    @property
    def estimatedCost(self):
        return self.deliveryFee + (self.weight * 5) + self.extraFee

    # Print Shipment
    def PrintShipment(self):

        print("\nExpress Shipment")

        super().PrintShipment()

        print("Extra Fee:", self.extraFee, "EGP")
        print("Estimated Cost:", self.estimatedCost, "EGP")


# =========================
# InternationalShipment Class
# =========================

class InternationalShipment(Shipment):

    def __init__(self, trackingCode, description, weight,
                 deliveryFee, destination,
                 destinationCountry, customsFee):

        super().__init__(
            trackingCode,
            description,
            weight,
            deliveryFee,
            destination
        )

        self._destinationCountry = ""
        self.destinationCountry = destinationCountry

        self._customsFee = 0
        self.customsFee = customsFee

    # DestinationCountry: Read / Write
    @property
    def destinationCountry(self):
        return self._destinationCountry

    @destinationCountry.setter
    def destinationCountry(self, value):
        if isinstance(value, str) and value.strip():
            self._destinationCountry = value
        else:
            raise ValueError("Invalid Destination Country!")

    # CustomsFee: Read / Write
    @property
    def customsFee(self):
        return self._customsFee

    @customsFee.setter
    def customsFee(self, value):
        if isinstance(value, (int, float)) and value >= 0:
            self._customsFee = value
        else:
            raise ValueError("Invalid Customs Fee!")

    # Override EstimatedCost
    @property
    def estimatedCost(self):
        return self.deliveryFee + (self.weight * 5) + self.customsFee

    # Print Shipment
    def PrintShipment(self):

        print("\nInternational Shipment")

        super().PrintShipment()

        print("Destination Country:", self.destinationCountry)
        print("Customs Fee:", self.customsFee, "EGP")
        print("Estimated Cost:", self.estimatedCost, "EGP")


# =========================
# DeliveryCenter Class
# =========================

class DeliveryCenter:

    def __init__(self, centerName):

        self.centerName = centerName
        self.__shipments = [None] * 20

    # Indexer Getter
    def __getitem__(self, index):

        if 0 <= index < 20:
            return self.__shipments[index]

        return None

    # Indexer Setter
    def __setitem__(self, index, shipment):

        if 0 <= index < 20:
            self.__shipments[index] = shipment

    # Add Shipment
    def AddShipment(self, shipment):

        for i in range(20):

            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False

    # Remove Shipment
    def RemoveShipment(self, trackingCode):

        for i in range(20):

            shipment = self.__shipments[i]

            if shipment is not None:

                if shipment.trackingCode == trackingCode:
                    self.__shipments[i] = None
                    return True

        return False

    # Print All Shipments
    def PrintAllShipments(self):

        print("\n================================")
        print("Delivery Center:", self.centerName)
        print("================================")

        for i in range(20):

            shipment = self.__shipments[i]

            if shipment is not None:

                shipment.PrintShipment()

                print("--------------------------------")


# =========================
# Main
# =========================

def main():

    # Create Delivery Center
    centerName = input("Enter Delivery Center Name: ")

    center = DeliveryCenter(centerName)

    # Create Standard Shipment
    print("\nEnter Standard Shipment Data")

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

    standard = StandardShipment(
        trackingCode,
        description,
        weight,
        deliveryFee,
        address
    )

    if center.AddShipment(standard):
        print("Shipment Added Successfully.")

    # Create Express Shipment
    print("\nEnter Express Shipment Data")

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

    extraFee = float(input("Extra Fee: "))

    express = ExpressShipment(
        trackingCode,
        description,
        weight,
        deliveryFee,
        address,
        extraFee
    )

    if center.AddShipment(express):
        print("Shipment Added Successfully.")

    # Create International Shipment
    print("\nEnter International Shipment Data")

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

    destinationCountry = input("Destination Country: ")
    customsFee = float(input("Customs Fee: "))

    international = InternationalShipment(
        trackingCode,
        description,
        weight,
        deliveryFee,
        address,
        destinationCountry,
        customsFee
    )

    if center.AddShipment(international):
        print("Shipment Added Successfully.")

    # Print All Shipments
    center.PrintAllShipments()

    # Search Shipment
    searchCode = input(
        "\nEnter a tracking code to search: "
    )

    found = False

    for i in range(20):

        shipment = center[i]

        if shipment is not None:

            if shipment.trackingCode == searchCode:

                print("\nShipment Found:")
                shipment.PrintShipment()

                found = True
                break

    if not found:
        print("Shipment Not Found!")

    # Remove Shipment
    removeCode = input(
        "\nEnter a tracking code to remove: "
    )

    if center.RemoveShipment(removeCode):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment Not Found!")

    # Print Remaining Shipments
    print("\n--- Remaining Shipments ---")

    center.PrintAllShipments()


if __name__ == "__main__":
    main()
