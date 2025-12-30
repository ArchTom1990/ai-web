from pymilvus import connections, utility

connections.connect(
    alias="default",
    host="192.168.0.9",
    port=19530,
    timeout=15
)

