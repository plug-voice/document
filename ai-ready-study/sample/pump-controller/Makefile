.PHONY: test coverage msg format-check docs-check

# 単体テスト（TP-001）
test:
	cmake -B build -DCOVERAGE=OFF > /dev/null
	cmake --build build > /dev/null
	ctest --test-dir build --output-on-failure

# 分岐カバレッジの判定（TP-002）
coverage:
	cmake -B build-cov -DCOVERAGE=ON > /dev/null
	cmake --build build-cov > /dev/null
	ctest --test-dir build-cov > /dev/null
	gcovr --root . --filter src/ --txt-metric branch --fail-under-branch 80 build-cov

# docs/task-messaging.md の表から、src/ipc/msg.h を生成する
msg:
	python3 tools/gen_msg_h.py

format-check:
	clang-format --dry-run --Werror src/pump/*.c src/pump/*.h tests/unit/*.cpp

# 文書の検査（見出し、番号、未確定の印、生成物との一致）
docs-check:
	npx markdownlint-cli2 --config tools/lint/spec.markdownlint-cli2.jsonc "specs/*/spec.md"
	npx markdownlint-cli2 --config tools/lint/plan.markdownlint-cli2.jsonc "specs/*/plan.md"
	npx markdownlint-cli2 --config tools/lint/adr.markdownlint-cli2.jsonc "docs/decisions/*.md"
	python3 tools/gen_msg_h.py --check
	python3 tools/check_docs.py
