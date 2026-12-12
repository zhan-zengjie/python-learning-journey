import argparse
import os
import shutil

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()


def build_db(docs_dir="docs", persist_dir="my_db"):
    texts = []
    names = []
    for name in os.listdir(docs_dir):
        full = os.path.join(docs_dir, name)
        with open(full, "r", encoding="utf-8") as f:
            texts.append(f.read())
            names.append(name)

    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
    chunks = splitter.create_documents(
        texts, metadatas=[{"source": name} for name in names]
    )

    embedding = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-zh-v1.5",
        encode_kwargs={"normalize_embeddings": True},
    )

    if os.path.exists(persist_dir):
        shutil.rmtree(persist_dir)

    return Chroma.from_documents(
        documents=chunks, embedding=embedding, persist_directory=persist_dir
    )


def ask(db, question, k=2):
    retriever = db.as_retriever(search_kwargs={"k": k})
    return retriever.invoke(question)


def make_llm():
    return ChatOpenAI(
        model="deepseek-chat",
        base_url="https://api.deepseek.com",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        temperature=0.2,
    )


def build_prompt(question, hits):
    context = "\n\n".join(f"[{c.metadata['source']}] {c.page_content}" for c in hits)
    return f"""你是一个只根据给定资料回答问题的助手。
规则：
1. 只能使用【资料】里的内容回答。
2. 资料里没有的信息，回答"资料中没有提到"，不要猜测。
3. 只有实际使用了资料回答时，才在末尾另起一行写"来源：文件名"；如果回答"资料中没有提到"，不要写来源。

【资料】
{context}

【问题】
{question}
"""


def answer(question, hits):
    return make_llm().invoke(build_prompt(question, hits)).content


def answer_stream(question, hits):
    llm = make_llm()
    prompt = build_prompt(question, hits)
    parts = []
    for chunk in llm.stream(prompt):
        print(chunk.content, end="", flush=True)
        parts.append(chunk.content)
    print()
    return "".join(parts)


def main():
    parser = argparse.ArgumentParser(description="本地文档 RAG 检索")
    parser.add_argument("question", help="要问的问题")
    parser.add_argument("-k", type=int, default=2, help="返回几块，默认 2")
    parser.add_argument("--docs", default="docs", help="文档目录，默认 docs")
    parser.add_argument("--stream", action="store_true", help="流式输出，边生成边打印")
    args = parser.parse_args()

    db = build_db(docs_dir=args.docs)
    hits = ask(db, args.question, args.k)
    sources = sorted({piece.metadata["source"] for piece in hits})

    print("====检索到的片段====")
    for piece in hits:
        print(f"[{piece.metadata['source']}] {piece.page_content}")

    print("====回答====")
    if args.stream:
        answer_stream(args.question, hits)
    else:
        reply = answer(args.question, hits)
        print(reply)

    print("====检索来源====")
    print(", ".join(sources))


if __name__ == "__main__":
    main()
