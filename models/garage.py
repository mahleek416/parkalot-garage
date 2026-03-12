class Garage:
    def __init__(
        self,
        garage_id,
        name,
        location,
        total_capacity
    ):
        self.garage_id = garage_id
        self.name = name
        self.location = location
        self.total_capacity = total_capacity

    def __str__(self):
        return (
            f"Garage({self.garage_id}) - {self.name} | {self.location} | capacity={self.total_capacity}"
        )