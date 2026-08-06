import json

data = dict()

cc = "~" # currunt cursor

with open("log.json") as log:
    data = json.load(log)

def pcc(): # print cc
    print(cc)

def ccc(new_cc):
    global cc
    if new_cc == "~":
        cc = new_cc
    else:
        new_cc_apart = new_cc.split("/")
        for part in new_cc_apart:
            if not part:
                new_cc_apart.remove(part)
        try:
            n_part = data[new_cc_apart[0]]

            if len(new_cc_apart) > 1:
                for part in new_cc_apart[1:]:
                    n_part = f"{n_part[part]}"

            cc = new_cc
        except KeyError:
            print(f"bash: ccc: {new_cc}: No such list or object")

def go_to_cc():
    global cc

    cc_apart = cc.split("/")
    n_part = data[cc_apart[0]]
    if len(cc_apart) > 1:
        for part in cc_apart[1:]:
            n_part = n_part[part]

    return n_part

def delete_object(name):
    global cc
    try:
        if cc != "~":
            n_part = go_to_cc()
            if isinstance(n_part[name], dict):
                n_part.pop(name)
            else:
                print("this is not object")
        else:
            if isinstance(data[name], dict):
                data.pop(name)
                cc = "~"            
            else:
                print("this is not object")
            
    except KeyError:
        print("this object doesn't exist")


def create_object(name):
    global cc
    if name:
        if cc == "~":
            data[name] = dict()
            cc = f"{name}"
        else:
            n_part = go_to_cc()
            n_part[name] = dict()
            cc = f"{cc}/{name}"

def create_labled_point(**name_and_text):
    global cc

    name = list(name_and_text)[0]
    if cc == "~":
            data[name] = name_and_text[name]
    else:
        n_part = go_to_cc()
        n_part[name] = name_and_text[name]
        cc = f"{cc}"

def delete_labled_point(name):
    global cc
    try:
        
        if cc == "~":
            if isinstance(data[name], str):
                data.pop(name)
            else:
                print("this is not a point")
        else:
            n_part = go_to_cc()
            if isinstance(n_part[name], str):
                n_part.pop(name)
            else:
                print("this is not a point")
    except KeyError:
        print("this point doesn't exist")

def remove_all():
    global data
    data = {}


with open("log.json", 'w') as log:
    json.dump(data, log)