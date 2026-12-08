import argparse
import os
import shutil

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter


def build_db(docs_dir="docs", persist_dir="my_db"):
    texts = []
    for name in os.listdir(docs_dir):
        full = os.path.join(docs_dir, name)
        with open(full, "r", encoding="utf-8") as f:
            texts.append(f.read())

    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
    chunks = splitter.create_documents(texts)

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


def main():
    parser = argparse.ArgumentParser(description="本地文档 RAG 检索")
    parser.add_argument("question", help="要问的问题")
    parser.add_argument("-k", type=int, default=2, help="返回几块，默认 2")
    args = parser.parse_args()

    db = build_db()
    results = ask(db, args.question, args.k)

    print("====匹配检索出来的内容====")
    for piece in results:
        print(piece.page_content)


if __name__ == "__main__":
    main()
