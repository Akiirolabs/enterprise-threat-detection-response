up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f --tail=200

replay:
	python3 scripts/replay_attack.py --es http://localhost:9200 --index soc-events --file data/sample_logs/attack_chain.jsonl

health:
	curl -s http://localhost:9200 | python3 -m json.tool

