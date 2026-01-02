import argparse
import json
import sys
import urllib.request
from urllib.error import URLError, HTTPError

def post_json(url: str, payload: dict) -> None:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        if resp.status not in (200, 201):
            raise RuntimeError(f"Unexpected status: {resp.status}")

def main() -> int:
    parser = argparse.ArgumentParser(description="Replay JSONL SOC events into Elasticsearch.")
    parser.add_argument("--es", required=True, help="Elasticsearch base URL (e.g., http://localhost:9200)")
    parser.add_argument("--index", required=True, help="Index name (e.g., soc-events)")
    parser.add_argument("--file", required=True, help="Path to JSONL file")
    args = parser.parse_args()

    bulk_endpoint = f"{args.es}/{args.index}/_doc"

    try:
        with open(args.file, "r", encoding="utf-8") as f:
            count = 0
            for line in f:
                line = line.strip()
                if not line:
                    continue
                event = json.loads(line)
                post_json(bulk_endpoint, event)
                count += 1
        print(f"[+] Replayed {count} events into index: {args.index}")
        print("[+] Open Kibana -> Discover and select the index 'soc-events'")
        return 0
    except FileNotFoundError:
        print(f"[-] File not found: {args.file}", file=sys.stderr)
        return 2
    except (json.JSONDecodeError) as e:
        print(f"[-] Invalid JSONL: {e}", file=sys.stderr)
        return 3
    except (HTTPError, URLError) as e:
        print(f"[-] Failed to send events to Elasticsearch: {e}", file=sys.stderr)
        return 4

if __name__ == "__main__":
    raise SystemExit(main())

