
from redis_utils import client

r = client.r

print("-----1-----")

r.set("shop:name", "My Online Shop")
r.set("shop:status", "active", ex=60)

print(r.get("shop:name"))
print(r.get("shop:status"))

print(" ")
print("-----2-----")

r.lpush("shop:products", "Laptop")
r.rpush("shop:products", "Phone", "Headphones")

print(r.lrange("shop:products", 0, -1))

r.expire("shop:products", 300)

print(" ")
print("-----3-----")

r.hset("product:laptop", mapping={
    "name": "Laptop",
    "price": 35000,
    "quantity": 5
})

r.hset("product:laptop", "price", 37000)

print(r.hgetall("product:laptop"))
print(r.hget("product:laptop", "price"))

print(" ")
print("-----4-----")

r.set("shop:visitors", 0)

for i in range(5):
    r.incr("shop:visitors")

r.incrby("shop:visitors", 100)

print(r.get("shop:visitors"))

print(" ")
print("-----5-----")

r.delete("shop:status")
r.delete("shop:products")

print("shop:status deleted:", not r.exists("shop:status"))
print("shop:products deleted:", not r.exists("shop:products"))