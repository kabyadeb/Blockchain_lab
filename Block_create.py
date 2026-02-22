import hashlib
import time

class block:
    def __init__(self,index,data,prev_hash):
        self.index=index
        self.data=data
        self.timestemp=time.time()
        self.prev_hash=prev_hash
        self.hash=self.create_hash()
    def create_hash(self):
        value=str(self.index)+str(self.data)+str(self.prev_hash)+str(self.timestemp)
        return hashlib.sha256(value.encode()).hexdigest()

genesis_block =block(1,"genesis block","0")
print("created\n")
print("index:",genesis_block.index)
print("data:",genesis_block.data)
print("Timestamp:",genesis_block.timestemp)
print("hash:",genesis_block.hash)
