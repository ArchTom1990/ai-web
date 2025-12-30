import dashscope
from constants.configuration import SYS_API_KEY
from pymilvus import connections
from pymilvus import FieldSchema, CollectionSchema, DataType, Collection

dashscope.api_key = SYS_API_KEY

input_texts = "衣服的质量杠杠的，很漂亮，不枉我等了这么久啊，喜欢，以后还来这里买"

resp = dashscope.TextEmbedding.call(
    model="text-embedding-v4",
    input=input_texts
)
print(resp)

vector = resp["output"]["embeddings"][0]["embedding"]

dim = len(vector)  # 获取embedding 的维度
print(dim)

connections.connect(
    alias="default",
    host="192.168.0.9",
    port="19530"
)

fields = [
    FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
    FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=len(vector)),
    FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=len(vector))
]

schema = CollectionSchema(fields, description="text embedding demo")

collection = Collection(name="text_embeddings", schema=schema)

collection.insert([
    [vector],  # embedding
    [input_texts]  # 原始文本
])

collection.flush()

print(vector)
