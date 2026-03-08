from collections import deque


def water_jug_bfs(capacity_a, capacity_b, target):
	if target > max(capacity_a, capacity_b):
		return None

	start = (0, 0)
	queue = deque([(start, [start])])
	visited = {start}

	while queue:
		(a, b), path = queue.popleft()

		if a == target or b == target:
			return path

		next_states = {
			(capacity_a, b),
			(a, capacity_b),
			(0, b),
			(a, 0),
			(max(0, a - (capacity_b - b)), min(capacity_b, b + a)),
			(min(capacity_a, a + b), max(0, b - (capacity_a - a))),
		}

		for state in next_states:
			if state not in visited:
				visited.add(state)
				queue.append((state, path + [state]))

	return None


def main():
	print("Water Jug Problem (AI using BFS)")
	print("Example: Jug A = 4, Jug B = 3, Target = 2")

	capacity_a = int(input("Enter capacity of Jug A: "))
	capacity_b = int(input("Enter capacity of Jug B: "))
	target = int(input("Enter target amount: "))

	solution = water_jug_bfs(capacity_a, capacity_b, target)

	if solution is None:
		print("No solution found.")
	else:
		print("\nSolution steps:")
		for step_number, (a, b) in enumerate(solution):
			print(f"Step {step_number}: Jug A = {a}, Jug B = {b}")


if __name__ == "__main__":
	main()
