# Classes

    # Create Classs

import copy


class DeliveryAddress:
    def __init__(self, city: str, street: str, building_number: int):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self) -> str:
        return str(self.BuildingNumber) + " " + self.Street + ", " + self.City


class Shipment:
    def __init__(self, tracking_code: str, description: str, weight: float,
                 delivery_fee: float, destination: DeliveryAddress):
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0.0
        self.__delivery_fee = delivery_fee
        self.Description = description
        self.Weight = weight
        self.Destination = destination

    # tracking code can only be read
    @property
    def TrackingCode(self) -> str:
        return self.__tracking_code

    # description with validation
    @property
    def Description(self) -> str:
        return self.__description

    @Description.setter
    def Description(self, value: str):
        if value.strip() == "":
            raise ValueError("Description can not be empty")
        self.__description = value

    # weight with validation
    @property
    def Weight(self) -> float:
        return self.__weight

    @Weight.setter
    def Weight(self, value: float):
        if value <= 0:
            raise ValueError("Weight must be more than 0")
        self.__weight = value

    # delivery fee: public get, private set
    @property
    def DeliveryFee(self) -> float:
        return self.__delivery_fee

    def __SetDeliveryFee(self, value: float):
        self.__delivery_fee = value

    # estimated cost is calculated, not stored
    @property
    def EstimatedCost(self) -> float:
        return self.__delivery_fee + (self.__weight * 5)

    def UpdateDeliveryFee(self, new_fee: float):
        if new_fee > 0:
            self.__SetDeliveryFee(new_fee)

    def PrintShipment(self):
        print("---Tracking Code:", self.__tracking_code)
        print("Description:", self.__description)
        print("Weight: %g KG" % self.__weight)
        print("Delivery Fee: %g EGP" % self.__delivery_fee)
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost: %g EGP" % self.EstimatedCost)


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    # indexer: get
    def __getitem__(self, index: int):
        if index >= 0 and index < 10:
            return self.__shipments[index]
        return None

    # indexer: set
    def __setitem__(self, index: int, shipment: Shipment):
        if index >= 0 and index < 10:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment: Shipment) -> bool:
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# main
def main():
    # Console Application Code
    center = DeliveryCenter()

    for i in range(3):
        print("Enter Shipment", i + 1, "Data")
        tracking_code: str = input("Tracking Code: ")
        description: str = input("Description: ")
        weight: float = float(input("Weight: "))
        delivery_fee: float = float(input("Delivery Fee: "))
        city: str = input("City: ")
        street: str = input("Street: ")
        building_number: int = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(tracking_code, description, weight, delivery_fee, address)

        if center.AddShipment(shipment):
            print()
            print("Shipment added successfully.")
            print()

    print("--- All Shipments")
    for i in range(3):
        shipment = center[i]
        if shipment is not None:
            shipment.PrintShipment()

    print()
    search_code: str = input("Enter a tracking code to search: ")

    found = None
    for i in range(10):
        shipment = center[i]
        if shipment is not None and shipment.TrackingCode == search_code:
            found = shipment
            break

    if found is not None:
        print("Shipment found:", found.TrackingCode, "-", found.Description)
    else:
        print("Shipment not found.")

    # copy of the address
    print()
    print("--- DeliveryAddress Copy")
    original = center[0].Destination
    copied = copy.copy(original)
    copied.City = "Giza"
    copied.BuildingNumber = 25
    print("Original:", original.GetFullAddress())
    print("Copy:", copied.GetFullAddress())


main()
