"""Proto package initializer."""
# Import all protobuf modules to make them available when importing from proto
from . import FreeFire_pb2
from . import main_pb2
from . import AccountPersonalShow_pb2

# Make them available at package level
__all__ = ['FreeFire_pb2', 'main_pb2', 'AccountPersonalShow_pb2']