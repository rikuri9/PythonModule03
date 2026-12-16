import typing
import random


players = [
    'alice',
    'bob',
    'charlie',
    'dylan',
    'riku'
]
actions = [
    'move',
    'eat',
    'sleep',
    'grab',
    'use',
    'climb',
    'release',
    'swim',
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield player, action


def consume_event(
    event_list: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while event_list:
        i = random.randrange(len(event_list))
        event = event_list[i]
        event_list[i:i + 1] = []
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")
    event_list: list[tuple[str, str]] = []
    for _ in range(10):
        event_list += [next(stream)]
    print(f"Built list of 10 events: {event_list}")
    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    main()
