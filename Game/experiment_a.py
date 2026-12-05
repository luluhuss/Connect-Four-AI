# Experiment (a): Alpha-Beta vs Alpha-Beta at different depths

import csv
import time
from collections import defaultdict
from board import Board
import alphabeta as ab

# configuration
GAME_TIME_LIMIT = 30 * 60           # 30 min per game 
MATCHUPS = [
    (2, 6),                         
    (6, 10),
    (2, 10),                                            
]
RESULTS_CSV = "results_a.csv"



# Compute the mean of a list of numbers
def _avg(xs):
    return sum(xs) / len(xs) if xs else 0.0


# Play one full game depth_yellow plays Yellow, depth_red plays Red
def play_one_game(depth_yellow, depth_red, time_limit=GAME_TIME_LIMIT):
    board = Board()
    player = ab.YELLOW
    plies = 0
    times = {ab.YELLOW: [], ab.RED: []}
    nodes = {ab.YELLOW: [], ab.RED: []}
    start = time.monotonic()

    while True:
        elapsed = time.monotonic() - start
        if elapsed > time_limit:
            return _result(None, "timeout", plies, elapsed, times, nodes)

        depth = depth_yellow if player == ab.YELLOW else depth_red

        t0 = time.monotonic()
        col, score = ab.choose_best_move(board, depth, player)
        dt = time.monotonic() - t0
        times[player].append(dt)
        nodes[player].append(ab.NODES)

        if col is None:                  
            return _result(None, "no_moves", plies, time.monotonic() - start,
                           times, nodes)

        board.make_move(col, player)        # choose_best_move made/undid internally
        plies += 1

        if board.check_winner(player):
            return _result(player, "win", plies, time.monotonic() - start,
                           times, nodes)
        if board.is_draw():
            return _result(None, "draw", plies, time.monotonic() - start,
                           times, nodes)

        player = ab.opponent(player)


# Package the outcome and per-player statistics of a single game into a dict
def _result(winner, end, plies, elapsed, times, nodes):
    return {
        "winner": winner, "end": end, "plies": plies, "time": elapsed,
        "avg_time_y": _avg(times[ab.YELLOW]),
        "avg_time_r": _avg(times[ab.RED]),
        "avg_nodes_y": _avg(nodes[ab.YELLOW]),
        "avg_nodes_r": _avg(nodes[ab.RED]),
    }


# Play two games: dA as Yellow, then dB as Yellow.
def run_matchup(dA, dB):
    results = []

    print(f"\n  Game 1: depth {dA} (Y) vs depth {dB} (R) ...", flush=True)
    r = play_one_game(dA, dB)
    r["depth_y"], r["depth_r"] = dA, dB
    results.append(r)
    _print_game(r)

    print(f"  Game 2: depth {dB} (Y) vs depth {dA} (R) ...", flush=True)
    r = play_one_game(dB, dA)
    r["depth_y"], r["depth_r"] = dB, dA
    results.append(r)
    _print_game(r)

    return results


# Print a single formatted summary line for a completed game.
def _print_game(r):
    if r["winner"] == ab.YELLOW:
        who = f"Yellow (d{r['depth_y']})"
    elif r["winner"] == ab.RED:
        who = f"Red (d{r['depth_r']})"
    else:
        who = "none"
    print(f"    end={r['end']:8s}  winner={who:18s}  plies={r['plies']:2d}  "
          f"time={r['time']:7.1f}s  "
          f"Y {r['avg_time_y']:6.2f}s/mv, {r['avg_nodes_y']:7.0f} nds  "
          f"R {r['avg_time_r']:6.2f}s/mv, {r['avg_nodes_r']:7.0f} nds",
          flush=True)


# Print aggregate win/draw counts and average metrics across all matchups.
def print_summary(all_results):
    print("\n" + "=" * 78)
    print("SUMMARY")
    print("=" * 78)
    by_matchup = defaultdict(list)
    for r in all_results:
        key = tuple(sorted([r["depth_y"], r["depth_r"]]))
        by_matchup[key].append(r)

    for (dA, dB), games in sorted(by_matchup.items()):
        deeper, shallower = max(dA, dB), min(dA, dB)
        deep_wins = shal_wins = draws = 0
        for g in games:
            if g["winner"] == ab.YELLOW and g["depth_y"] == deeper:
                deep_wins += 1
            elif g["winner"] == ab.RED and g["depth_r"] == deeper:
                deep_wins += 1
            elif g["end"]  == "draw":
                draws += 1
            else:
                shal_wins += 1
        avg_plies = _avg([g["plies"] for g in games])
        avg_time = _avg([g["time"] for g in games])
        print(f"depth {deeper} vs {shallower}: "
              f"deeper={deep_wins}  shallower={shal_wins}  draws={draws}  "
              f"avg_plies={avg_plies:.1f}  avg_time={avg_time:.1f}s")



# Run all configured matchups save results to CSV and print summary
def main():
    print(f"Game time limit: {GAME_TIME_LIMIT // 60} min")
    print(f"Matchups: {MATCHUPS}")
   

    all_results = []
    for dA, dB in MATCHUPS:
        print(f"\n=== Matchup: depth {dA} vs depth {dB} ===")
        t0 = time.monotonic()
        all_results.extend(run_matchup(dA, dB))
        print(f"  matchup elapsed: {time.monotonic() - t0:.1f}s", flush=True)

    with open(RESULTS_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "depth_y", "depth_r", "winner", "end", "plies", "time",
            "avg_time_y", "avg_time_r", "avg_nodes_y", "avg_nodes_r",
        ])
        writer.writeheader()
        for r in all_results:
            writer.writerow(r)

    print_summary(all_results)
    print(f"\nWrote {len(all_results)} rows to {RESULTS_CSV}")


if __name__ == "__main__":
    main()
