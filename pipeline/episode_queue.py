"""Stable, seeded ordering for the main CurioKids episode queue."""
import json
import os

def _rank(seed, episode_id):
    value = 2166136261
    for byte in f"{seed}:{episode_id}".encode("utf-8"):
        value = ((value ^ byte) * 16777619) & 0xFFFFFFFF
    return value

def sort_episodes(episodes, root, folder):
    """Sort the main Shorts queue by a stable shuffle; other queues keep their legacy order."""
    main_folder = os.path.abspath(os.path.join(root, "episodes"))
    if os.path.abspath(folder) == main_folder:
        path = os.path.join(main_folder, "queue_order.json")
        if os.path.exists(path):
            data = json.load(open(path, encoding="utf-8"))
            seed = data.get("seed")
            if seed:
                episodes.sort(key=lambda e: (_rank(seed, e["id"]), e["id"]))
                return episodes
            order = data.get("order", [])
            ranks = {eid: i for i, eid in enumerate(order)}
            episodes.sort(key=lambda e: (0, ranks[e["id"]]) if e["id"] in ranks else (1, e["id"]))
            return episodes
    episodes.sort(key=lambda e: (0, float(e["order"])) if isinstance(e.get("order"), (int, float)) else (1, 0.0))
    return episodes
