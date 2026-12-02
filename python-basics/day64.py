import threading
import time


def task(name, seconds):
    print(f"{name} 开始")
    time.sleep(seconds)
    print(f"{name} 结束")


def run_serial():
    start = time.time()
    task("A", 1)
    task("B", 1)
    task("C", 1)

    print(f"串行总耗时: {time.time() - start:.2f} 秒")


def run_threaded():
    start = time.time()
    threads = []
    for name in ["A", "B", "C"]:
        t = threading.Thread(target=task, args=(name, 1))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print(f"并发总耗时: {time.time() - start:.2f} 秒")


if __name__ == "__main__":
    run_serial()
    run_threaded()
