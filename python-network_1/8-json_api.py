#!/usr/bin/python3
"""Sends a letter to the search_user API and displays the first result."""
import requests
import sys

if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else ""
    r = requests.post("http://0.0.0.0:5000/search_user", data={"q": q})
    try:
        js = r.json()
        if js:
            print("[{}] {}".format(js.get("id"), js.get("name")))
        else:
            print("No result")
    except ValueError:
        print("Not a valid JSON")
