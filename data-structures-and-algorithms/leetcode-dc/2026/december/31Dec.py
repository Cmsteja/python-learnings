
def main(edges):
    first_edge = edges[0]
    second_edge = edges[1]
    return first_edge[0] if first_edge[0] in second_edge else first_edge[1]

if __name__ == '__main__':
    main([[1,2],[1,3]])