import json

with open("log.json") as log:
    data = json.load(log)

depth = 0
last_depth = depth
last_co_len = 0 # last currun object length
last_os_len = [] # last objects length
spaces = 0
def loos(co): # loop over objects
    global depth, last_depth, last_co_len, spaces

    len_co = len(co)
    keys = list(co.keys())
    for key in keys:
        if co[key]:
            if depth == last_depth:
                spaces += 0
                last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth > last_depth:
                spaces += 5 + round(last_co_len/2)
                last_os_len.append( 5 + round( len(key) / 2 ))
            elif depth < last_depth:
                spaces -= last_os_len[depth]

            last_co_len = len(key)
            print(f"{" " * spaces}|--> {key} depth = {depth}, last depth = {last_depth} len_co = {len(co)}")

            if len_co - 1:
                len_co -= 1

            last_depth = depth
            depth += 1
            loos(co[key])
        else:
            if depth == last_depth:
                spaces += 0
            elif depth > last_depth:
                spaces += 5 + round(last_co_len/2)
                last_os_len.append( 5 + round( len(key) / 2 ))
            elif depth < last_depth:
                spaces -= last_os_len[depth]
                
            print(f"{" " * spaces}|--> {key} depth = {depth}, last depth = {last_depth} len_co = {len(co)}\n")
            last_depth = depth
            if not(len_co - 1):
                depth -= 1
            else:
                len_co -= 1
            
loos(data)

print(last_os_len)
print(data)