def main(n):
    if n == 0:
        return "Green"
    elif n == 30:
        return "Orange"
    elif 30<n<=90:
        return "Red"
    else:
        return "Invalid"
if __name__ == "__main__":
    print(main(30))