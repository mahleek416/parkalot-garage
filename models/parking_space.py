class ParkingSpace:
    def __init__(
        self,
        space_id,
        level,
        space_number,
        status,
        garage_id
    ):
        self.space_id = space_id
        self.level = level
        self.space_number = space_number
        self.status = status
        self.garage_id = garage_id

    def __str__(self):
        return (
            f"Space({self.space_id}) - "
            f"Garage={self.garage_id} | "
            f"Level={self.level} | "
            f"Number={self.space_number} | "
            f"Status={self.status}"
        )