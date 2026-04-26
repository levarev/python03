import sys

print("=== Player Score Analytics ===")
lists = []
for n in sys.argv[1:]:
    try:
        lists.append(int(n))
    except ValueError:
        print(f"Invalid parameter: {n}")
if len((lists)) < 1:
    print("No scores provided. Usage: python3"
          "ft_score_analytics.py <score1> <score2> ...")
else:
    print(f"Scores processed: {lists}")
    print(f"Total players: {len(lists)}")
    print(f"Total score: {sum(lists)}")
    print(f"Average score: {sum(lists) / len(lists)}")
    print(f"High score: {max(lists)}")
    print(f"Low score: {min(lists)}")
    print(f"Score Range: {max(lists) - min(lists)}")
