import copy


# class for the address
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return str(self.BuildingNumber) + " " + self.Street + ", " + self.City


# class for one shipment
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.Description = description
        self.Weight = weight
        self.__delivery_fee = delivery_fee
        self.Destination = destination

    # TrackingCode: read only
    @property
    def TrackingCode(self):
        return self.__tracking_code

    # Description: read/write with validation
    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value.strip() == "":
            raise ValueError("Description can not be empty")
        self.__description = value

    # Weight: read/write with validation
    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be more than 0")
        self.__weight = value

    # DeliveryFee: public getter, private setter
    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, value):
        self.__delivery_fee = value

    # EstimatedCost: calculated property (not stored)
    @property
    def EstimatedCost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    def PrintShipment(self):
        print("---Tracking Code:", self.__tracking_code)
        print("Description:", self.__description)
        print("Weight: %g KG" % self.__weight)
        print("Delivery Fee: %g EGP" % self.__delivery_fee)
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost: %g EGP" % self.EstimatedCost)


# class for the center, it holds maximum 10 shipments
class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    # indexer
    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 10:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# ---------------- Main ----------------
center = DeliveryCenter()

for i in range(3):
    print("Enter Shipment", i + 1, "Data")
    tracking_code = input("Tracking Code: ")
    description = input("Description: ")
    weight = float(input("Weight: "))
    delivery_fee = float(input("Delivery Fee: "))
    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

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
search_code = input("Enter a tracking code to search: ")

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

# DeliveryAddress copy behavior
print()
print("--- DeliveryAddress Copy")
original = center[0].Destination
copied = copy.copy(original)
copied.City = "Giza"
copied.BuildingNumber = 25
print("Original:", original.GetFullAddress())
print("Copy:", copied.GetFullAddress())