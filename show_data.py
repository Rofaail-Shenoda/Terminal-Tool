import json

with open("log.json") as log:
    data = json.load(log)

depth = 0
last_depth = depth
last_co = None # last currun object length
last_os_len = [] # last objects length
spaces = 0
def loos(co): # loop over objects
    global depth, last_depth, last_co, spaces

    len_co = len(co)
    keys = list(co.keys())
    for key in keys:
        if co[key]:
            if depth == last_depth:
                spaces += 0
                # last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth > last_depth:
                spaces += 5 + round(len(last_co)/2)
                # last_os_len.append( 5 + round( len(key) / 2 ))
            elif depth < last_depth:
                spaces -= last_os_len[depth]

            if not(last_co == None):
                last_os_len.append(round(len(last_co)/2)+5)

            last_co = key
            print(f"{" " * spaces}|--> {key} depth = {depth} | last depth = {last_depth}")

            if len_co - 1:
                len_co -= 1

            last_depth = depth
            depth += 1
            loos(co[key])
        else:
            if depth == last_depth:
                spaces += 0
            elif depth > last_depth:
                spaces += 5 + round(len(last_co)/2)
                # last_os_len.append( 5 + round( len(key) / 2 ))
            elif depth < last_depth:
                spaces -= last_os_len[depth]
                
            print(f"{" " * spaces}|--> {key} depth = {depth} | last depth = {last_depth}")
            last_depth = depth
            if not(len_co - 1):
                depth -= 1
                print()
            else:
                len_co -= 1
                last_os_len.append(round(len(last_co)/2)+5)

            
loos(data)

print(last_os_len)