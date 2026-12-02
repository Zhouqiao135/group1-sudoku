def merge_dicts(dict1,dict2):
    merged_dict=dict1
    merged_dict.update(dict2)
    return merged_dict

print(merge_dicts({"name": "John"}, {"age": 30}))