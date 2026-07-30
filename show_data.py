import json

with open("log.json") as log:
    data = json.load(log)

def schart(data, spaces = 0, child = 0):
    keys = list(data.keys())
    for key in keys:
        co = data[key] # currunt object
        print(f"{spaces * " " }{"|--> " if child else ""}{key}", end = "")
        for k in co.keys():
            if k:
                print(f"--> {k}")
                spaces += len(key) + len(k) + 4
                if co[k]:
                    schart(co[k], spaces, 1)
                else:
                    spaces = 0


    
schart(data)