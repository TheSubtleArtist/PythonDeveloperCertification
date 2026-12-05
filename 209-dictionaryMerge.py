def merge_dicts(dict1, dict2):
    # Merge two dictionaries, using values from dict2 for duplicate keys
    merged = dict1.copy()
    merged.update(dict2)
    return merged
    