class BatteryError(Exception):
    """Base error for the battery system."""


class UnknownMissileTypeError(BatteryError):
    pass


class InvalidIndexError(BatteryError):
    pass


class NotEnoughMissilesError(BatteryError):
    pass
