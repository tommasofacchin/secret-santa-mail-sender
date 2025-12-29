import random
from typing import List, Dict

Participant = Dict[str, str]

def generate_secret_santa_pairs(participants: List[Participant]) -> List[Dict[str, Participant]]:

    if len(participants) < 2:
        raise ValueError("Insert at least 2 participants.")

    givers = participants[:]
    receivers = participants[:]

    for _ in range(1000):
        random.shuffle(receivers)
        if all(g["email"] != r["email"] for g, r in zip(givers, receivers)):
            break
    else:
        raise RuntimeError("Cannot generate pairs.")

    pairs = []
    for giver, receiver in zip(givers, receivers):
        pairs.append({"giver": giver, "receiver": receiver})
    return pairs
