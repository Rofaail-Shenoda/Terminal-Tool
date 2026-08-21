import json

with open("log.json") as log:
    data = json.load(log)

depth = 0
last_depth = depth
last_co = None # last currun object length
last_os_len = [] # last objects length
spaces = 0
x = 0
# contents = ""
list_of_depths = []

# the fathers len list = tfll
tfll = [[]]

# create true & false list of fathers
taflof = []

def ctaflof(co):
    global taflof
    keys = list(co.keys())
    len_co = len(co)
    for key in keys:
        if co[key]:
            if len_co - 1:
                taflof.append(True)
                len_co -= 1
            else:
                taflof.append(False)
            ctaflof(co[key])
        else:
            len_co -= 1

    return taflof

def ctfll(co):
    global depth, last_depth, last_co, spaces, list_of_depths, x

    len_co = len(co)
    keys = list(co.keys())
    for key in keys:

        list_of_depths.append(depth)

        # if len(list_of_depths) > 1:
        #     x = 0
        #     for i in range( len(list_of_depths) ):

        #         if i+1 < len(list_of_depths):
        #             if list_of_depths[ i+1 ] > list_of_depths[i]:
        #                 x += 1

        #             elif list_of_depths[i+1] < list_of_depths[i]:
        #                 x -= list_of_depths[i] - list_of_depths[i+1]

        #             else:
        #                 x += 0


        if co[key]:
            if depth == last_depth:
                spaces += 0
                last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth > last_depth:
                # try:
                #     tfll.append( spaces-tfll[-1] )
                # except IndexError:
                tfll[x].append( spaces )

                spaces += 5 + round(len(last_co)/2)
                last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth < last_depth:
                # spaces -= last_os_len[depth]
                # tfll.pop()
                tfll.append(list())
                x += 1

            last_co = key

            if len_co - 1:
                len_co -= 1


            last_depth = depth
            depth += 1
        
            ctfll(co[key])
            spaces -= 5 + round( len(last_co)/2 )
            depth -= 1
        else:
            if depth == last_depth:
                spaces += 0

            elif depth > last_depth:
                # try:
                    # tfll.append( spaces-tfll[-1] )``
                # except IndexError:
                tfll[x].append( spaces )

                spaces += 5 + round(len(last_co)/2)
                last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth < last_depth:
                # spaces -= last_os_len[depth]
                # tfll.append([])
                # x += 1
                pass
                
            last_depth = depth
            # if not(len_co - 1):
            #     depth -= 1
            # else:
            #     len_co -= 1
    return tfll, list_of_depths

# print(list_of_depths)


# the fathers len list = tfll
tfll = ctfll(data)[0]


# create true & false list of fathers
taflof = ctaflof(data)

depth = 0
last_depth = depth
last_co = None # last currun object length
last_os_len = [] # last objects length
spaces = 0
contents = ''
list_of_depths = []

def loos(co): # loop over objects
    global depth, last_depth, last_co, spaces, contents, list_of_depths, x


    len_co = len(co)
    keys = list(co.keys())
    for key in keys:

        list_of_depths.append(depth)

        # if len(list_of_depths) > 1:
        #     x = 0
        #     for i in range( len(list_of_depths) ):
        
        #         if i+1 < len(list_of_depths):
        #             if list_of_depths[ i+1 ] > list_of_depths[i]:
        #                 x += 1
        
        #             elif list_of_depths[i+1] < list_of_depths[i]:
        #                 x -= list_of_depths[i] - list_of_depths[i+1]
        
        #             else:
        #                 x += 0
        contents = ''
        spaces += x
        x = 0
        if co[key]:
            
            if depth == last_depth:
                spaces += 0
                last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth > last_depth:
                spaces += 5 + round(len(last_co)/2)
                last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth < last_depth:
                for n in range(last_depth - depth):
                    spaces -= last_os_len[depth-(n+1)] - 1
                if spaces < 0 :
                    spaces = 0


            last_co = key


            for i in range(len(taflof[:depth])):
                # if i == depth:
                #     break
                if taflof[i]:
                    contents += f"{ (tfll[i]-x) * " "}|"

                    # if depth != last_depth:
                    spaces -= tfll[i] 
                    x += tfll[i]

            

            if spaces == 0:
                print(f"{contents}{" " * (spaces)}|--> {key} depth = {depth} | last depth = {last_depth}")
            else:
                print(f"{contents}{" " * (spaces)}|--> {key} depth = {depth} | last depth = {last_depth}")
            
 

            if len_co - 1:
                len_co -= 1
            
                # taflof.pop(depth-1)
                # tfll.pop(depth-1)

            last_depth = depth
            depth += 1
            loos(co[key])
            depth -= 1
        else:
            if depth == last_depth:
                spaces += 0

            elif depth > last_depth:
                spaces += 5 + round(len(last_co)/2)
                last_os_len.append( 5 + round( len(key) / 2 ))

            elif depth < last_depth:
                for n in range(last_depth - depth):
                    spaces -= last_os_len[depth-(n+1)] - 1
    
                if spaces < 0 :
                    spaces = 0

  
            
                
            
            for i in range(len(taflof[:depth])):
                # if i == depth:
                #     break
                if taflof[i]:
                    contents += f"{(tfll[i]-x) * " "}|"

                    # if depth != last_depth:
                    spaces -= tfll[i] 
                    x += tfll[i]

            if spaces == 0:
                print(f"{contents}{" " * (spaces)}|--> {key} depth = {depth} | last depth = {last_depth} spaces = {spaces}")
            else:
                print(f"{contents}{" " * (spaces)}|--> {key} depth = {depth} | last depth = {last_depth} spaces = {spaces}")

            if not(len_co - 1):
                # depth -= x+1
                print(contents)
                # taflof.pop(depth-1)
                # tfll.pop(depth-1)
            else:
                len_co -= 1


            last_depth = depth

        # x += 1
        # contents = ''

            
# loos(data)

print(tfll)
# print(taflof)

# print(list_of_depths)
# list_of_depths = []
# depth = 0
# last_depth = 0
# print(ctfll(data)[1])