from multiprocessing import Process

def startJarvis():
    print("Process 1 is running.")
    from main import start
    start()

def listenHotword():
    print("Process 2 is running.")
    from engine.feature import hotword
    hotword()

if __name__ == "__main__":
    p1 = Process(target=startJarvis)
    p2 = Process(target=listenHotword)

    p1.start()
    p2.start()

    p1.join()
    p2.join()