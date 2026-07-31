import json

with open("log.json") as log:
    data = json.load(log)

def loos(co,spaces = 0, last_co_len = 0, depth = 0, last_depth = 0): # loop over objects
    keys = list(co.keys())
    for key in keys:
        if co[key]:
            print(f"{" " * spaces }|--> {key}")
            if depth != last_depth or (depth == 0 and last_depth == 0):
                spaces += len(key)
            loos(co[key], spaces, len(key), depth+1, depth)
            spaces -= len(key)
        else:
            print(f"{" " * spaces }|--> {key}\n")
loos(data)