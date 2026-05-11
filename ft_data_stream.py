import typing
import random

players = ["bob", "alice", "dilan", "charlie"]

actions = ["run", "eat", "sleep", "grab", "move", "climb", "swim", "release"]

def gen_event() -> tuple:
	while (True):
		act: tuple = (random.choice(players), random.choice(actions))
		yield act

def consume_event(list_act) -> None:
	for i in range(len(list_act)):
		index = random.randrange(len(list_act))
		yield list_act.pop(index)


if __name__ == "__main__":
	print("=== Game Data Stream Processor ===")
	event: typing.Generator = gen_event()
	for i in range(1000):
		print(i)
		act = next(event)
		print(f"Event {i}: Player {act[0]} did action {act[1]}")
	list_act: list = []
	for i in range(10):
		act = next(event)
		list_act += [act]
	print(f"Built list of 10 events: {list_act}")
	rem: typing.Generator = consume_event(list_act)
	for i in range(len(list_act)):
		poped = next(rem)
		print(f"Got event from list: {poped}")
		print(f"Remains in list: {list_act}")
