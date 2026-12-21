from multiprocessing import Process


def square(n):
    print("Square =", n * n)


if __name__ == "__main__":

    p1 = Process(target=square, args=(2,))
    p2 = Process(target=square, args=(3,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()