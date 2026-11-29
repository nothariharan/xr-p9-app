from p9a.core import shared_name as a_shared
from p9b.tools import shared_name

from app.local import twin


def call_b(s):
    return shared_name(s)


def call_a_alias(s):
    return a_shared(s)


def call_local_twin(s):
    return twin(s)
