import threading
import time


count = 0
lock = threading.Lock()


def worker(times):
    global count
    for _ in range(times):
        tmp = count
        time.sleep(0.0001)
        count = tmp + 1


def worker_locked(times):
    global count
    for _ in range(times):
        with lock:
            tmp = count
            time.sleep(0.0001)
            count = tmp + 1


def reset():
    global count
    count = 0


def run_without_lock(times):
    reset()
    start = time.time()
    t1 = threading.Thread(target=worker, args=(times,))
    t2 = threading.Thread(target=worker, args=(times,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(
        f"无锁: count = {count}（期望 {times * 2}），耗时 {time.time() - start:.2f} 秒"
    )


def run_with_lock(times):
    reset()
    start = time.time()
    t1 = threading.Thread(target=worker_locked, args=(times,))
    t2 = threading.Thread(target=worker_locked, args=(times,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(
        f"加锁: count = {count}（期望 {times * 2}），耗时 {time.time() - start:.2f} 秒"
    )


if __name__ == "__main__":
    run_without_lock(200)
    run_with_lock(200)
