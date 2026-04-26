import json

def patch_json(source, patch):
    for key in patch:
        if patch[key] is None:
            source.pop(key, None)
        

        elif key in source and isinstance(source[key], dict) and isinstance(patch[key], dict):
            patch_json(source[key], patch[key])
        
        
        else:
            source[key] = patch[key]
    
    return source



source = json.loads(input())
patch = json.loads(input())


result = patch_json(source, patch)

print(json.dumps(result, separators=(',', ':'), sort_keys=True))