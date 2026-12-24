"""Stable, seeded ordering for the main CurioKids episode queue."""
import hashlib, json, os

def sort_episodes(episodes, root, folder):
    main_folder = os.path.abspath(os.path.join(root, "episodes"))
    if os.path.abspath(folder) == main_folder:
        path = os.path.join(main_folder, "queue_order.json")
        if os.path.exists(path):
            data = json.load(open(path, encoding="utf-8"))
            seed = data.get("seed")
            if seed:
                episodes.sort(key=lambda e: hashlib.sha256(f"{seed}:{e['id']}".encode("utf-8")).hexdigest())
                return episodes
            order = data.get("order", [])
            rank = {eid: i for i, eid in enumerate(order)}
            episodes.sort(key=lambda e: (0, rank[e["id"]]) if e["id"] in rank else (1, e["id"]))
            return episodes
    episodes.sort(key=lambda e: (0, float(e["order"])) if isinstance(e.get("order"), (int, float)) else (1, 0.0))
    return episodes
