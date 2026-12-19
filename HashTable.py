# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# HashTable: A simple key-value store that groups items into buckets based
# on a hash of the key. If two keys produce the same hash, both are stored
# inside the same inner dictionary (bucket) to handle collisions.
# ---------------------------------------------------------------------------
class HashTable:
    # -----------------------------------------------------------------------
    # __init__: Starts with an empty dictionary to hold all hash buckets.
    # -----------------------------------------------------------------------
    def __init__(self):
        self.collection = {}

    # -----------------------------------------------------------------------
    # hash: Turns a string key into a number by summing the Unicode value
    # (ord) of each character.
    # -----------------------------------------------------------------------
    def hash(self,key):
        return sum(ord(char) for char in key)

    # -----------------------------------------------------------------------
    # add: Computes the key's hash, creates a bucket if it doesn't exist yet,
    # and stores the key-value pair inside that bucket.
    # -----------------------------------------------------------------------
    def add(self,key,value):
        self.hash(key)
        if self.hash(key) not in self.collection:
            self.collection[self.hash(key)] = {}
        self.collection[self.hash(key)][key] = value
    
    # -----------------------------------------------------------------------
    # remove: Deletes the key-value pair from its bucket if both the bucket
    # and the key exist.
    # -----------------------------------------------------------------------
    def remove(self,key):
        self.hash(key)
        if self.hash(key) in self.collection and key in self.collection[self.hash(key)]:
            del self.collection[self.hash(key)][key]  

    # -----------------------------------------------------------------------
    # lookup: Returns the value stored for the given key, or None if the key
    # is not found.
    # -----------------------------------------------------------------------
    def lookup(self,key):
        self.hash(key)
        if self.hash(key) in self.collection and key in self.collection[self.hash(key)]:
            return self.collection[self.hash(key)][key] 
        return None