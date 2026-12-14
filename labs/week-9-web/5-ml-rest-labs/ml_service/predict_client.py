"""Lab 5.3: call the ML service from Python, from this computer or from anywhere on the Internet.

Run:  python predict_client.py                                  (list the models)
      python predict_client.py iris 5.1 3.5 1.4 0.2             (one prediction)
      python predict_client.py iris --batch iris_samples.csv    (many predictions in one request)
      python predict_client.py --base http://3.91.20.15 iris 6.7 3.0 5.2 2.3   (a server on AWS)
"""
import argparse
import csv
import sys

import requests


def main():
    parser = argparse.ArgumentParser(description="ML service client")
    parser.add_argument("--base", default="http://127.0.0.1:5000", help="where the service runs")
    parser.add_argument("model", nargs="?", help="model name, for example iris")
    parser.add_argument("values", nargs="*", type=float, help="the feature values, in order")
    parser.add_argument("--batch", help="a CSV file with a header row of feature names")
    options = parser.parse_args()
    base = options.base.rstrip("/")

    try:
        if not options.model:
            for meta in requests.get(f"{base}/api/models", timeout=10).json():
                names = ", ".join(f["name"] for f in meta["features"][:4])
                more = "" if len(meta["features"]) <= 4 else f", ... ({len(meta['features'])} in all)"
                print(f"{meta['name']:<8} {meta['title']}  [inputs: {names}{more}]")
            return
        if options.batch:
            with open(options.batch, newline="", encoding="utf-8") as f:
                instances = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]
            body = {"instances": instances}
        else:
            body = {"features": options.values}       # a plain list, in feature order
        response = requests.post(f"{base}/api/models/{options.model}/predict", json=body, timeout=10)
    except requests.exceptions.RequestException as error:
        sys.exit(f"Cannot reach {base}: {error}")

    if not response.ok:
        sys.exit(f"{response.status_code} {response.reason}: {response.json().get('detail')}")
    result = response.json()
    for number, p in enumerate(result["predictions"], 1):
        print(f"{number:>3}. {p['label']:<12} confidence {p['confidence']:.1%}")
    seconds = response.elapsed.total_seconds() * 1000
    print(f"Round trip {seconds:.0f} ms; the model itself took {result['model_ms']} ms.")


if __name__ == "__main__":
    main()
