import typing
import random


ALL_PLAYERS: list[str] = [
    "alice",
    "bob",
    "charlie",
    "dylan"
]

ALL_ACTIONS: list[str] = [
    "run",
    "eat",
    "sleep",
    "grab",
    "move",
    "climb",
    "swim",
    "use",
    "release"
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(ALL_PLAYERS), random.choice(ALL_ACTIONS))


def consume_event(events: list[tuple[str, str]]) -> \
        typing.Generator[tuple[str, str], None, None]:
    while events:
        event = random.choice(events)
        events.remove(event)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    print()

    stream = gen_event()
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")

    events: list[tuple[str, str]] = []
    stream = gen_event()
    for i in range(10):
        events.append(next(stream))
    print(f"Built list of 10 events: {events}")

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
