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


def ft_remove_one(
    event_list: list[tuple[str, str]], target: tuple[str, str]
) -> list[tuple[str, str]]:
    result: list[tuple[str, str]] = []
    removed = False
    for event in event_list:
        if event == target and not removed:
            removed = True
        else:
            result += [event]
    return result


def gen_event() -> tuple[str, str]:
    player = random.choice(players)
    action = random.choice(actions)
    return player, action


def consume_event(
    event_list: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while event_list:
        event = random.choice(event_list)
        event_list[:] = ft_remove_one(event_list, event)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    for i in range(1000):
        player, action = gen_event()
        print(f"Event {i}: Player {player} did action {action}")
    event_list: list[tuple[str, str]] = []
    for _ in range(10):
        event_list += [gen_event()]
    print(f"Built list of 10 events: {event_list}")
    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    main()
