"""Lab 4.3: a command-line client for the Tasks API, written with requests.

Run (with the service running):
    python tasks_client.py list
    python tasks_client.py add "Read the REST chapter" high
    python tasks_client.py done 1
    python tasks_client.py delete 1
Use another server (a partner's laptop, a VM, AWS) with --base:
    python tasks_client.py --base http://192.168.1.23:5000 list
"""
import argparse

import requests


def main():
    parser = argparse.ArgumentParser(description="Tasks API client")
    parser.add_argument("--base", default="http://127.0.0.1:5000", help="where the service runs")
    parser.add_argument("command", choices=["list", "add", "done", "delete"])
    parser.add_argument("args", nargs="*")
    options = parser.parse_args()
    api = options.base.rstrip("/") + "/api/tasks"

    try:
        if options.command == "list":
            response = requests.get(api, timeout=5)
        elif options.command == "add":
            title = options.args[0] if options.args else "Untitled"
            priority = options.args[1] if len(options.args) > 1 else "normal"
            response = requests.post(api, json={"title": title, "priority": priority}, timeout=5)
        elif options.command == "done":
            response = requests.patch(f"{api}/{options.args[0]}", json={"done": True}, timeout=5)
        else:
            response = requests.delete(f"{api}/{options.args[0]}", timeout=5)
    except requests.exceptions.ConnectionError:
        print(f"Cannot reach {options.base}. Is the service running?")
        return
    except IndexError:
        print("This command needs a task id, for example:  python tasks_client.py done 1")
        return

    print(f"{response.request.method} {response.url} -> {response.status_code} {response.reason}")
    if response.status_code == 204:
        print("(no body: the task is gone)")
    elif not response.ok:
        print("Error:", response.json().get("detail"))
    elif options.command == "list":
        for task in response.json():
            mark = "x" if task["done"] else " "
            print(f"  [{mark}] {task['id']:>3}  {task['priority']:<7} {task['title']}")
    else:
        print(response.json())


if __name__ == "__main__":
    main()
