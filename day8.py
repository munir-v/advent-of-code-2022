import os

day = 8
input_file = os.path.expanduser('~/Documents/Coding Projects/advent-of-code-2022/input/day'+str(day)+'.txt')

def read_input():
    with open(input_file,'r') as f:
        return f.read().split()

input = read_input()

def part1():
    visible_trees = 2 * (len(input) + len(input[0])-2) # perimeter
    map = [[0 for j in range(len(input[i])-1)] for i in range(len(input)-1)]

    for i, line in enumerate(input[1:]):
        for j, tree in enumerate(input[i][1:]):
            print(tree)
    
    # return map
    # return visible_trees

def part2():
    pass

def main():
    print(part1())
    # print(part2())

main()