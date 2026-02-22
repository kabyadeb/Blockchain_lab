import hashlib
import time 

class block :
    def __init__(self,data,index,prev_hash):
        self.index=index
        self.timestamp=time.time()
        self.data=data
        self.prev_hash=prev_hash
        self.hash=self.create_hash()

    def create_hash(self):
        var=str(self.index)+str(self.data)+str(self.prev_hash)+str(self.timestamp)
        return hashlib.sha256(var.encode()).hexdigest()
    
class blockchain:
    def __init__(self):
        self.chain = [self.genesis_block()]
    def genesis_block(self):
        return block(0,"genesis block","0")
    def add_block(self,data):
        prev_hash=self.chain[-1].hash
        new_block =block(len(self.chain),"data",prev_hash)
        self.chain.append(new_block)
    def traverse(self):
        for i in self.chain:
            print(f"index:{i}")
            print(f"Data:{i.data}")
            print(f"hash:{i.hash}")
            print(f"timestamp:{i.timestamp}")
            print("-"*40)

bc=blockchain()
for i in range(1,5):
    bc.add_block(f"chain{i} added")

bc.traverse()