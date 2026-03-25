"""
JSON Explorer — Explore, query, and transform JSON files from the command line.
Zero dependencies — pure Python stdlib.

Usage:
    python json_explorer.py data.json                    # Pretty print
    python json_explorer.py data.json --path users.0.name  # Extract nested value
    python json_explorer.py data.json --keys             # List all keys
    python json_explorer.py data.json --flatten           # Flatten nested structure
    python json_explorer.py data.json --stats             # JSON statistics
"""

import json
import sys


def explore(data, path=""):
    if isinstance(data, dict):
        return {f"{path}.{k}" if path else k: explore(v, f"{path}.{k}" if path else k) 
                for k, v in data.items()}
    elif isinstance(data, list):
        return {f"{path}[{i}]": explore(v, f"{path}[{i}]") for i, v in enumerate(data)}
    return data


def get_path(data, path):
    keys = path.replace("[", ".").replace("]", "").split(".")
    current = data
    for key in keys:
        if not key:
            continue
        if isinstance(current, list):
            current = current[int(key)]
        elif isinstance(current, dict):
            current = current[key]
        else:
            return None
    return current


def flatten(data, prefix=""):
    items = {}
    if isinstance(data, dict):
        for k, v in data.items():
            new_key = f"{prefix}.{k}" if prefix else k
            items.update(flatten(v, new_key))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            items.update(flatten(v, f"{prefix}[{i}]"))
    else:
        items[prefix] = data
    return items


def get_all_keys(data, prefix=""):
    keys = set()
    if isinstance(data, dict):
        for k, v in data.items():
            path = f"{prefix}.{k}" if prefix else k
            keys.add(path)
            keys.update(get_all_keys(v, path))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            keys.update(get_all_keys(v, f"{prefix}[]"))
    return keys


def stats(data):
    flat = flatten(data)
    types = {}
    for v in flat.values():
        t = type(v).__name__
        types[t] = types.get(t, 0) + 1
    
    print(f"\n📊 JSON Statistics:")
    print(f"   Total keys: {len(flat)}")
    print(f"   Max depth: {max(k.count('.') + k.count('[') for k in flat.keys()) if flat else 0}")
    print(f"   Types: {dict(sorted(types.items(), key=lambda x: -x[1]))}")
    
    if isinstance(data, list):
        print(f"   Root: array ({len(data)} items)")
    elif isinstance(data, dict):
        print(f"   Root: object ({len(data)} keys)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python json_explorer.py <file.json> [options]")
        sys.exit(1)
    
    filepath = sys.argv[1]
    
    if filepath == "-":
        data = json.load(sys.stdin)
    else:
        with open(filepath) as f:
            data = json.load(f)
    
    if "--path" in sys.argv:
        idx = sys.argv.index("--path")
        path = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else ""
        result = get_path(data, path)
        print(json.dumps(result, indent=2, default=str))
    elif "--keys" in sys.argv:
        keys = sorted(get_all_keys(data))
        for k in keys:
            print(f"  {k}")
        print(f"\n  ({len(keys)} keys total)")
    elif "--flatten" in sys.argv:
        flat = flatten(data)
        print(json.dumps(flat, indent=2, default=str))
    elif "--stats" in sys.argv:
        stats(data)
    else:
        print(json.dumps(data, indent=2, default=str))
