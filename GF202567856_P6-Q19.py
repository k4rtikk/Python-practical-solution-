"""
Food Delivery Order Status Tracker
Student: Kartik Thakur | Reg ID: GF202567856 | Question Set: P6-Q19
Concepts: Classes & Objects, Dictionaries (state transitions), Custom Exceptions, Lists
"""


# Custom exception for status changes that are not allowed
class InvalidTransitionError(Exception):
    pass


# Allowed transitions: dictionary of sets (current status -> set of next statuses)
ALLOWED = {
    "PLACED": {"ACCEPTED", "CANCELLED"},
    "ACCEPTED": {"PREPARING", "CANCELLED"},
    "PREPARING": {"PICKED_UP"},
    "PICKED_UP": {"DELIVERED"},
    "DELIVERED": set(),
    "CANCELLED": set(),
}


class Order:
    def __init__(self, order_id):
        self.order_id = order_id
        self.__status = None      # private status
        self.history = []         # list of (status, minute)

    @property
    def status(self):
        """Read-only access to the private status."""
        return self.__status

    def update(self, new_status, minute):
        # First event must be PLACED
        if self.__status is None:
            if new_status != "PLACED":
                raise InvalidTransitionError("Order must start as PLACED")
        # Otherwise the move must be in the allowed transitions
        elif new_status not in ALLOWED[self.__status]:
            raise InvalidTransitionError(f"{self.__status} -> {new_status} not allowed")
        # Time must not go backwards
        if self.history and minute < self.history[-1][1]:
            raise ValueError(f"time went backwards ({minute} < {self.history[-1][1]})")
        self.__status = new_status
        self.history.append((new_status, minute))


# Events exactly as given: (order, status, minute)
events = [
    ("O1", "PLACED", 0), ("O1", "ACCEPTED", 2), ("O1", "PREPARING", 5),
    ("O1", "PICKED_UP", 22), ("O1", "DELIVERED", 38),
    ("O2", "PLACED", 3), ("O2", "ACCEPTED", 4), ("O2", "DELIVERED", 20),
    ("O2", "PREPARING", 9), ("O2", "PICKED_UP", 30), ("O2", "DELIVERED", 47),
    ("O3", "PLACED", 6), ("O3", "CANCELLED", 8), ("O3", "ACCEPTED", 9),
    ("O4", "PLACED", 10), ("O4", "ACCEPTED", 12), ("O4", "PREPARING", 11),
]

orders = {}
for oid, status, minute in events:
    order = orders.setdefault(oid, Order(oid))
    try:
        order.update(status, minute)
    except (InvalidTransitionError, ValueError) as e:
        print(f"REJECTED {oid} {status} {minute}: {type(e).__name__} - {e}")

# Histories, delivery times and summary
summary = {}
for oid, o in orders.items():
    print(f"\n{oid} history: {o.history}")
    summary[o.status] = summary.get(o.status, 0) + 1
    if o.status == "DELIVERED":
        total = o.history[-1][1] - o.history[0][1]
        print(f"{oid} delivery time: {total} min", "-> LATE" if total > 40 else "-> on time")

print("\nSummary:", summary)
