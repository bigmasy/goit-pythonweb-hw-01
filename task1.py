import logging
from abc import ABC, abstractmethod


def setup_logger(name="vehicle_factory"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    if not logger.handlers:
        logger.addHandler(handler)
    return logger


logger = setup_logger()


class Vehicle(ABC):
    def __init__(self, make, model, spec):
        self.make = make
        self.model = model
        self.spec = spec

    @abstractmethod
    def start_engine(self):
        pass


class Car(Vehicle):
    def start_engine(self):
        logger.info(f"{self.make} {self.model}: Двигун запущено")


class Motorcycle(Vehicle):
    def start_engine(self):
        logger.info(f"{self.make} {self.model}: Мотор заведено")


class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make, model):
        pass

    @abstractmethod
    def create_motorcycle(self, make, model):
        pass


class USVehicleFactory(VehicleFactory):
    def create_car(self, make, model):
        return Car(make, model, "US Spec")

    def create_motorcycle(self, make, model):
        return Motorcycle(make, model, "US Spec")


class EUVehicleFactory(VehicleFactory):
    def create_car(self, make, model):
        return Car(make, model, "EU Spec")

    def create_motorcycle(self, make, model):
        return Motorcycle(make, model, "EU Spec")


# Використання
us_factory = USVehicleFactory()
car_us = us_factory.create_car("Ford", "Mustang")
moto_us = us_factory.create_motorcycle("Harley-Davidson", "Sportster")

car_us.start_engine()
moto_us.start_engine()

print("-" * 50)

eu_factory = EUVehicleFactory()
car_eu = eu_factory.create_car("Volkswagen", "Golf")
moto_eu = eu_factory.create_motorcycle("BMW", "R1250")

car_eu.start_engine()
moto_eu.start_engine()
