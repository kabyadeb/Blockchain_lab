import time
import hashlib

class block:
    def __init__(self,index,data,prev_hash):
        self.index=index
        self.data=data
        self.timestamp=time.time()
        self.prev_hash=prev_hash
        self.hash = self.create_hash()
    def create_hash(self):
        var=str(self.index)+str(self.timestamp)+str(self.prev_hash)+str(self.data)
        return hashlib.sha256(var.encode("utf-8")).hexdigest()
    

class Blockchain:
    def __init__(self):
        self.chain=[self.genesis_block()]
    def genesis_block(self):
        return block(0,"genesis block","0")
    def add_block(self,data):
        prev_hash=self.chain[-1].hash
        new_block=block(len(self.chain),data,prev_hash)
        self.chain.append(new_block)
    def traverse(self):
        for i in self.chain :
            print("index",i.index)
            print("timestamp",i.timestamp)
            print("data:",i.data)
            print("hash:",i.hash)
            print("prev hash:",i.prev_hash)
            print("-"*40)

bc=Blockchain()
for i in range(1,5):
    bc.add_block("block"+str(i))
    
bc.add_block("first block")
bc.add_block("second block")
bc.add_block("third block")
bc.traverse()