import hashlib
import time

class block:
    def __init__(self,index,data,prev_hash):
        self.index=index
        self.data=data
        self.timestamp=time.time()
        self.prev_hash=prev_hash
        self.hash=self.create_hash()
        self.Nonce=0
    def create_hash(self):
        var=str(self.index)+str(self.data)+str(self.prev_hash)+str(self.timestamp)
        return hashlib.sha256(var.encode()).hexdigest()
class blockchain:
    def __init__(self):
        self.chain=[self.genesis_block()]
    def genesis_block(self):
        return block(0,"genesis block","0")
    def add_block(self,data):
        prev_hash=self.chain[-1].hash
        new_block=block(len(self.chain),data,prev_hash)
        self.chain.append(new_block)
    def traverse(self):
        for i in self.chain:
            print("index",i.index)
            print("timestamp",i.timestamp)
            print("data:",i.data)
            print("hash:",i.hash)
            print("prev hash:",i.prev_hash)
            print("-"*40)

bc=blockchain()
for i in range (1,5):
    bc.add_block(f"block {i}")
bc.traverse()