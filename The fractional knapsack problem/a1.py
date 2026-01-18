class Item:
    def __init__(self,profit,weight):
        self.profit = profit
        self.weight = weight
    
def fractionalKnapsack(W,arr):
    arr.sort(key=lambda x: (x.profit/x.weight), reverse=True)

    finalValue = 0.0

    for item in arr:
        if item.weight<=W:
            W -= item.weight
            finalValue+= item.profit

        else:
            finalValue+= item.profit * W / item.weight
            break

    return finalValue

if __name__ =="__main__":
    W = 50
    arr = [Item(150,30), Item(70,45), Item(90,50)]

    max_val=fractionalKnapsack(W,arr)
    print(max_val)