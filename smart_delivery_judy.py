import copy
# Classes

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
        if delivery_fee <= 0:
            raise ValueError("Delivery fee must be more than 0")
        if destination is None:
            raise ValueError("Destination can not be empty")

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
        print("Tracking Code : " + self.__tracking_code)
        print("Description   : " + self.__description)
        print("Weight        : %g KG" % self.__weight)
        print("Delivery Fee  : %g EGP" % self.__delivery_fee)
        print("Destination   : " + self.Destination.GetFullAddress())
        print("Estimated Cost: %g EGP" % self.EstimatedCost)


class StandardShipment(Shipment):
    def PrintShipment(self):
        print("Standard Shipment")
        print()
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code: str, description: str, weight: float,
                 delivery_fee: float, destination: DeliveryAddress,
                 extra_fee: float):
        super().__init__(tracking_code, description, weight,
                         delivery_fee, destination)
        self.__extra_fee = 0.0
        self.ExtraFee = extra_fee

    # extra fee with validation
    
    @property
    def ExtraFee(self) -> float:
        return self.__extra_fee

    @ExtraFee.setter
    def ExtraFee(self, value: float):
        if value < 0:
            raise ValueError("Extra fee can not be less than 0")
        self.__extra_fee = value

    @property
    def EstimatedCost(self) -> float:
        return self.DeliveryFee + (self.Weight * 5) + self.__extra_fee

    def PrintShipment(self):
        print("Express Shipment")
        print()
        print("Tracking Code : " + self.TrackingCode)
        print("Description   : " + self.Description)
        print("Weight        : %g KG" % self.Weight)
        print("Delivery Fee  : %g EGP" % self.DeliveryFee)
        print("Extra Fee     : %g EGP" % self.__extra_fee)
        print("Destination   : " + self.Destination.GetFullAddress())
        print("Estimated Cost: %g EGP" % self.EstimatedCost)


class InternationalShipment(Shipment):
    def __init__(self, tracking_code: str, description: str, weight: float,
                 delivery_fee: float, destination: DeliveryAddress,
                 destination_country: str, customs_fee: float):
        super().__init__(tracking_code, description, weight,
                         delivery_fee, destination)
        self.__destination_country = ""
        self.__customs_fee = 0.0
        self.DestinationCountry = destination_country
        self.CustomsFee = customs_fee

    # destination country with validation
    
    @property
    def DestinationCountry(self) -> str:
        return self.__destination_country

    @DestinationCountry.setter
    def DestinationCountry(self, value: str):
        if value is None or value.strip() == "":
            raise ValueError("Destination country can not be empty")
        self.__destination_country = value

    # customs fee with validation
    
    @property
    def CustomsFee(self) -> float:
        return self.__customs_fee

    @CustomsFee.setter
    def CustomsFee(self, value: float):
        if value < 0:
            raise ValueError("Customs fee can not be less than 0")
        self.__customs_fee = value

    @property
    def EstimatedCost(self) -> float:
        return self.DeliveryFee + (self.Weight * 5) + self.__customs_fee

    def PrintShipment(self):
        print("International Shipment")
        print()
        print("Tracking Code       : " + self.TrackingCode)
        print("Description         : " + self.Description)
        print("Weight              : %g KG" % self.Weight)
        print("Delivery Fee        : %g EGP" % self.DeliveryFee)
        print("Destination Country : " + self.__destination_country)
        print("Customs Fee         : %g EGP" % self.__customs_fee)
        print("Destination         : " + self.Destination.GetFullAddress())
        print("Estimated Cost      : %g EGP" % self.EstimatedCost)


class DeliveryCenter:
    def __init__(self):
        self.CenterName = ""
        self.__shipments = [None] * 20

    # indexer: get
    def __getitem__(self, index: int):
        if index >= 0 and index < 20:
            return self.__shipments[index]
        return None

    # indexer: set
    def __setitem__(self, index: int, shipment: Shipment):
        if index >= 0 and index < 20:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment: Shipment) -> bool:
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, tracking_code: str) -> bool:
        for i in range(20):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.TrackingCode == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def PrintAllShipments(self):
        print("========================================")
        print("Delivery Center : " + self.CenterName)
        print("========================================")

        for i in range(20):
            shipment = self[i]
            if shipment is not None:
                shipment.PrintShipment()
                print()
                print("----------------------------------------")
                print()


# main
def main():
    # Console Application Code
    center = DeliveryCenter()
    center.CenterName = input("Enter Delivery Center Name: ")

    # Standard Shipment
    print()
    print("Enter Standard Shipment Data")
    tracking_code: str = input("Tracking Code: ")
    description: str = input("Description: ")
    weight: float = float(input("Weight: "))
    delivery_fee: float = float(input("Delivery Fee: "))
    city: str = input("City: ")
    street: str = input("Street: ")
    building_number: int = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)
    standard_shipment = StandardShipment(tracking_code, description, weight,
                                         delivery_fee, address)

    if center.AddShipment(standard_shipment):
        print("Shipment Added Successfully.")
    else:
        print("Delivery center is full.")

    # Express Shipment
    print()
    print("Enter Express Shipment Data")
    tracking_code = input("Tracking Code: ")
    description = input("Description: ")
    weight = float(input("Weight: "))
    delivery_fee = float(input("Delivery Fee: "))
    extra_fee: float = float(input("Extra Fee: "))
    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)
    express_shipment = ExpressShipment(tracking_code, description, weight,
                                       delivery_fee, address, extra_fee)

    if center.AddShipment(express_shipment):
        print("Shipment Added Successfully.")
    else:
        print("Delivery center is full.")

    # International Shipment
    print()
    print("Enter International Shipment Data")
    tracking_code = input("Tracking Code: ")
    description = input("Description: ")
    weight = float(input("Weight: "))
    delivery_fee = float(input("Delivery Fee: "))
    destination_country: str = input("Destination Country: ")
    customs_fee: float = float(input("Customs Fee: "))
    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)
    international_shipment = InternationalShipment(
        tracking_code, description, weight, delivery_fee, address,
        destination_country, customs_fee)

    if center.AddShipment(international_shipment):
        print("Shipment Added Successfully.")
    else:
        print("Delivery center is full.")

    print()
    center.PrintAllShipments()

    search_code: str = input("Enter a tracking code to search: ")

    found = None
    for i in range(20):
        shipment = center[i]
        if shipment is not None and shipment.TrackingCode == search_code:
            found = shipment
            break

    if found is not None:
        print("Shipment found:", found.TrackingCode, "-", found.Description)
    else:
        print("Shipment not found.")

    print()
    remove_code: str = input("Enter a tracking code to remove: ")

    if center.RemoveShipment(remove_code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")

    print()
    print("--- Remaining Shipments")
    center.PrintAllShipments()

    # copy of the address
    print("--- DeliveryAddress Copy")
    original = None
    for i in range(20):
        if center[i] is not None:
            original = center[i].Destination
            break

    copied = copy.copy(original)
    copied.City = "Giza"
    copied.BuildingNumber = 25
    print("Original:", original.GetFullAddress())
    print("Copy:", copied.GetFullAddress())
main()
