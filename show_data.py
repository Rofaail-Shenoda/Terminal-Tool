import json

with open("log.json") as log:
    data = json.load(log)

def loos(co,spaces = 0, last_co_len = 0, depth = 0, last_depth = 0): # loop over objects
    keys = list(co.keys())
    for key in keys:
        if co[key]:
            if depth > last_depth:
                spaces += 5 + round(last_co_len/2)

            elif depth == 0 and last_depth == 0:
                spaces = 0
                
            else:
                spaces -= 5 + round(last_co_len/2)
            print(f"{" " * spaces }|--> {key}")
            loos(co[key], spaces, len(key), depth+1, depth)
        else:
            spaces += 5 + round(last_co_len/2)
            print(f"{" " * spaces }|--> {key}\n")
            depth -= 1
loos(data)