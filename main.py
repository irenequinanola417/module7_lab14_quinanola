import threading
import time
import queue

def download_worker(files, q):
    try:
        if not files:
            q.put("Error: No files to download.")
            return

        total = len(files)

        for i, file in enumerate(files, start=1):
            q.put(f"Starting download: {file}")
            time.sleep(2)

            q.put(f"Completed {file} ({i}/{total})")

        q.put("DONE")

    except Exception as e:
        q.put(f"Error occurred: {str(e)}")


def main():
    files = ["file1.jpg", "file2.mp4", "file3.pdf", "file4.png"]

    q = queue.Queue()

    worker = threading.Thread(target=download_worker, args=(files, q))
    worker.start()

    print("Main thread is running...")

    while True:
        try:
            message = q.get(timeout=1)
            print(message)

            if message == "DONE":
                break

        except queue.Empty:
            print("Waiting for updates...")

    worker.join()
    print("All downloads completed. Program exiting.")


if __name__ == "__main__":
    main()