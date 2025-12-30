import dashscope
from constants.configuration import SYS_API_KEY
from pymilvus import connections, Collection

# =====================
# 1. DashScope 配置
# =====================
dashscope.api_key = SYS_API_KEY

# =====================
# 2. 连接 Milvus
# =====================
connections.connect(
    alias="default",
    host="192.168.0.9",
    port="19530"
)

# =====================
# 3. 加载 Collection
# =====================
collection = Collection("text_embeddings")
collection.load()

print(collection.indexes)

print("当前向量数量：", collection.num_entities)

# =====================
# 4. 查询文本 → 向量
# =====================
query_text = "这件衣服质量很好，很漂亮"

resp = dashscope.TextEmbedding.call(
    model="text-embedding-v4",
    input=query_text
)

query_vector = resp["output"]["embeddings"][0]["embedding"]

# =====================
# 5. 向量相似度搜索
# =====================
search_params = {
    "metric_type": "COSINE",
    "params": {
        "nprobe": 10
    }
}

results = collection.search(
    data=[query_vector],
    anns_field="embedding",
    param=search_params,
    limit=5,
    output_fields=["text"]
)

# =====================
# 6. 打印结果
# =====================
print("\n===== 搜索结果 =====")
for hit in results[0]:
    print(f"相似度: {hit.score:.4f}")
    print(f"文本: {hit.entity.get('text')}")
    print("---------------")
