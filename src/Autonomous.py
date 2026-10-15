"""coordinates
[2,1] [1,2] blue Base
[-2,-1] [-1,-2] red base
postion [2,1,]
blue side yellow [1,1] [2,2]
red side [-1,-1][-2,-2]


path(quad)
    if quad == 1 blue
        return [[2,1][1,1][2,1][2,1][2,1]]
    if quad == 2
        return [[base][cone1][base][cone 2][base]]
    if quad == 3
        return [[base][cone1][base][cone 2][base]]
    if quad == 4
        return [[base][cone1][base][cone 2][base]]

path = path()

crane()
    is holding = bool
    if is holding = ture:
        if coordinates == base:
        drop()
        else:
            continue
    else:
        if coordinates == cone
            pick up()


autonomous
    while elasped time < 15s:
        pid(path[i])               
        crane()
        i+=1
    
#add some sensor fusion."""


coordinate_base_blue = [[2,1],[1,2]]
coordinate_base_red = [[-2,-1],[-1,-2]]
coordinate_cone_blue = [[]]