import os
import sys

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()


def build_db(docs_dir="docs"):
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
    return Chroma.from_documents(documents=chunks, embedding=embedding)


def ask(db, question, k=2):
    retriever = db.as_retriever(search_kwargs={"k": k})
    return retriever.invoke(question)


def answer(question, hits):
    context = "\n\n".join(f"[{c.metadata['source']}] {c.page_content}" for c in hits)
    prompt = f"""你是一个只根据给定资料回答问题的助手。
规则：
1. 只能使用【资料】里的内容回答。
2. 资料里没有的信息，回答"资料中没有提到"，不要猜测。
3. 只有实际使用了资料回答时，才在末尾另起一行写"来源：文件名"；如果回答"资料中没有提到"，不要写来源。

【资料】
{context}

【问题】
{question}
"""
    llm = ChatOpenAI(
        model="deepseek-chat",
        base_url="https://api.deepseek.com",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        temperature=0.2,
    )
    return llm.invoke(prompt).content


def main():
    question = sys.argv[1] if len(sys.argv) > 1 else "食堂有什么吃的？"
    db = build_db()
    hits = ask(db, question)
    print(answer(question, hits))


if __name__ == "__main__":
    main()
