class BlockTranspositionCipher:
    def __init__(self, text, key, decrypt=False):
        self.text = text
        self.key = key
        self.decrypt = decrypt
        self.block_size = len(key)
        self._validate_key()
        self.key_indices = [ord(ch.lower()) - 97 for ch in key]
        perm = sorted(range(self.block_size), key=lambda i: self.key_indices[i])
        if decrypt:
            self.perm = perm
        else:
            inv = [0] * self.block_size
            for i, p in enumerate(perm):
                inv[p] = i
            self.perm = inv
        self.blocks = []
        for i in range(0, len(text), self.block_size):
            block = text[i:i+self.block_size].ljust(self.block_size)
            self.blocks.append(block)
        self.idx = 0

    def _validate_key(self):
        if not self.key.isalpha():
            raise ValueError("Ключ должен состоять только из английских букв")
        if len(set(self.key.lower())) != len(self.key):
            raise ValueError("Буквы в ключе должны быть уникальны (без учёта регистра)")

    def __iter__(self):
        self.idx = 0
        return self

    def __next__(self):
        if self.idx >= len(self.blocks):
            raise StopIteration
        block = self.blocks[self.idx]
        new_block = [''] * self.block_size
        for new_pos, old_pos in enumerate(self.perm):
            new_block[new_pos] = block[old_pos]
        self.idx += 1
        return ''.join(new_block)