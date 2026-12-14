import threading
import time


def task(name, seconds):
    print(f"{name} 开始")
    time.sleep(seconds)
    print(f"{name} 结束")


def run_serial():
    t = time.time()
    for name in ["A", "B", "C"]:
        task(name, 1)
    print(f"串行总耗时:{time.time() - t:.2f}")


def run_threaded():
    t = time.time()
    threads = []
    for name in ["A", "B", "C"]:
        r = threading.Thread(target=task, args=(name, 1))
        threads.append(r)
        r.start()
    for r in threads:
        r.join()
    print(f"并发总耗时:{time.time() - t:.2f}")


if __name__ == "__main__":
    run_serial()
    run_threaded()
