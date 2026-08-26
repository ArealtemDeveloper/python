from datetime import date


class Room:
    def __init__(self, number: int, price: float):
        self.number = number
        self.price = price

    def get_price(self) -> float:
        return self.price


class StandardRoom(Room):
    pass


class Suite(Room):
    def __init__(self, number: int, price: float, multiplier: float):
        super().__init__(number, price)
        self.multiplier = multiplier

    def get_price(self) -> float:
        return self.price * self.multiplier


class Booking:
    def __init__(self, room: Room, date_from: date, date_to: date):
        self.room = room
        self.date_from = date_from
        self.date_to = date_to
        self.is_cancelled = False

    def cancel(self):
        self.is_cancelled = True


class Hotel:
    def __init__(self, name: str):
        self.name = name
        self.rooms: list[Room] = []
        self.bookings: list[Booking] = []

    def add_room(self, room: Room):
        self.rooms.append(room)

    def get_available_rooms(self, date_from: date, date_to: date):
        available_rooms = []

        for room in self.rooms:
            is_available = True

            for booking in self.bookings:
                if booking.is_cancelled:
                    continue

                if booking.room == room:
                    dates_intersect = (
                        date_from < booking.date_to
                        and date_to > booking.date_from
                    )

                    if dates_intersect:
                        is_available = False
                        break

            if is_available:
                available_rooms.append(room)

        return available_rooms

    def book_room(self, room: Room, date_from: date, date_to: date):
        available_rooms = self.get_available_rooms(date_from, date_to)

        if room not in available_rooms:
            return None

        booking = Booking(room, date_from, date_to)
        self.bookings.append(booking)

        return booking

    def cancel_booking(self, booking: Booking):
        booking.cancel()

    def get_booked_rooms(self):
        return [
            booking.room
            for booking in self.bookings
            if not booking.is_cancelled
        ]