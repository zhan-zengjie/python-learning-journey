import json

from demo_rag import answer, ask, build_db

CASES_PATH = "eval_cases.json"


def load_cases(path=CASES_PATH):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate(cases):
    db = build_db()
    correct = 0
    for case in cases:
        question = case["question"]
        chunks = ask(db, question, k=2)
        reply = answer(question, chunks)

        ok = any(word in reply for word in case["expect_any"])

        preview = reply.replace("\n", " ")[:30]
        mark = "✓" if ok else "✗"
        print(f"{mark} {question} {preview}")
        if ok:
            correct += 1
    return correct


def main():
    cases = load_cases()
    correct = evaluate(cases)
    print(f"答对 {correct} / 共 {len(cases)} 题")


if __name__ == "__main__":
    main()
