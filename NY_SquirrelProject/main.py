import pandas as pd
import csv

squirrel_dp = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

def squirrel_color_segregator():
    squirrels_dic = {"Black": 0, "Gray": 0, "Cinnamon": 0}

    for color in squirrel_dp["Primary Fur Color"]:
        if color == "Black":
            squirrels_dic[color] += 1
        elif color == "Gray":
            squirrels_dic[color] += 1
        elif color == "Cinnamon":
            squirrels_dic[color] += 1
    return squirrels_dic

squirrels_color_dic = squirrel_color_segregator()

df = pd.DataFrame({
    'Color': list(squirrels_color_dic.keys()),
    'Count': list(squirrels_color_dic.values())
})
df.to_csv("squirrels_color_dic.csv", index=False)