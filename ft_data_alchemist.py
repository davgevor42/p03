import random

if __name__ == "__main__":
	print("=== Game Data Alchemist ===")
	names: list[str] = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory", "john", "kevin", "Liam"]
	print(f"\n{names}")

	capitalized_names: list[str] = [i.capitalize() for i in names]
	print (f"New list with all names capitalized: {capitalized_names}")

	only_capitalized_names: list[str] = [i for i in names if i == i.capitalize()]
	print (f"New list of capitalized names only: {only_capitalized_names}")

	scores: dict[str, int] = {i: random.randrange(1, 1000) for i in capitalized_names}
	print(f"Score dict: {scores}")

	total: int = 0
	for i in scores:
		total += scores[i]


	avg: int = total / len(capitalized_names)
	print (f"Score average is: {round(avg, 2)}")

	high_scores: dict[str, int] = {i: scores[i] for i in scores if scores[i] > avg}

	print(f"High scores: {high_scores}")