import argparse
import os
import shutil

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter


def build_db(docs_dir="docs", persist_dir="my_db"):
    # TODO 1：读取 docs_dir 下所有 .txt 文件，每个文件的内容放进 texts（list）
    #   提示：os.listdir / os.path.join / open / append（和你刚才写的一样）
    texts = []
    for name in os.listdir(docs_dir):
        full = os.path.join(docs_dir, name)
        with open(full, "r", encoding="UTF-8") as f:
            texts.append(f.read())

    # TODO 2：切块，chunk_size=100，chunk_overlap=20
    #   提示：create_documents(texts)，传 list，不要套 []
    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
    chunks = splitter.create_documents(texts)

    # 真嵌入（这块直接给你，不用改）
    embedding = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-zh-v1.5",
        encode_kwargs={"normalize_embeddings": True},
    )

    # TODO 3：旧库存在就先删掉
    if os.path.exists(persist_dir):
        shutil.rmtree(persist_dir)

    # TODO 4：建库并返回
    return Chroma.from_documents(
        documents=chunks, embedding=embedding, persist_directory=persist_dir
    )


def ask(db, question, k=2):
    # TODO 5：建检索器，k 用参数传进去
    retriever = db.as_retriever(search_kwargs={"k": k})
    # TODO 6：返回检索结果
    return retriever.invoke(question)


def main():
    parser = argparse.ArgumentParser(description="本地文档 RAG 检索")
    parser.add_argument("question", help="要问的问题")
    parser.add_argument("-k", type=int, default=2, help="返回几块，默认 2")
    args = parser.parse_args()

    # TODO 7：调用 build_db 建库
    db = build_db()

    # TODO 8：调用 ask，传 args.question 和 args.k
    results = []
    results = ask(db,args.question, args.k)
    print("====匹配检索出来的内容====")
    for piece in results:
        print(piece.page_content)


if __name__ == "__main__":
    main()
