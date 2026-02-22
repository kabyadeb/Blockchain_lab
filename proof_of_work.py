import time
import hashlib

class block:
    def __init__(self,index,data,prev_hash):
        self.index=index
        self.timestap=time.time()
        self.data=data
        self.Nonse=0
        self.prev_hash =prev_hash
        self.hash=self.create_hash()
    def create_hash(self):
        var=str(self.index)+str(self.timestap)+str(self.Nonse)+str(self.prev_hash)+str(self.data)
        return hashlib.sha256(var.encode("utf-8")).hexdigest()
    
    def proof_of_work(self,difficulty):
        target="0"*difficulty
        while not self.hash.startswith(target):
            self.Nonse+=1
            self.hash=self.create_hash()
        return self.hash


class blockchain:
    def __init__(self,difficulty=3):
        self.chain=[self.genesis_block()]
        self.difficulty =difficulty

    def genesis_block(self):
        return block(0,"genesis block","0")
    
    def add_block(self, data):
        prev_hash=self.chain[-1].hash
        new_block =block(len(self.chain),data,prev_hash)
        new_block.proof_of_work(self.difficulty)
        self.chain.append(new_block)
    
    def traverse(self):
        for b in self.chain:
            print("Index:", b.index)
            print("Timestamp:", b.timestap)
            print("Data:", b.data)
            print("Previous Hash:", b.prev_hash)
            print("Nonce:", b.Nonse)
            print("Hash:", b.hash)
            print("-"*40)

bc=blockchain()
bc.add_block("first one")
bc.add_block("second one")
bc.add_block("Third one")
bc.traverse()
