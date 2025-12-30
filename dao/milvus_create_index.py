from pymilvus import connections, Collection

connections.connect(
    alias="default",
    host="192.168.0.9",
    port="19530"
)

collection = Collection("text_embeddings")

collection.create_index(
    field_name="embedding",
    index_params={
        "metric_type": "COSINE",
        "index_type": "IVF_FLAT",
        "params": {"nlist": 128}
    }
)

print("索引创建完成")
