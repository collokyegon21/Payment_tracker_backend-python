from utils_functions import check_name, check_phone


class Person:
    

    def __init__(self, person_id, name, phone):
        self._id = person_id
        self._purchases = []
        self.name = name    
        self.phone = phone

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = check_name(value)

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = check_phone(value)

    @property
    def purchases(self):
        return list(self._purchases)

    def add_purchase(self, purchase):
        if purchase not in self._purchases:
            self._purchases.append(purchase)

    def to_dict(self):
        return {"id": self._id, "name": self._name, "phone": self._phone}
