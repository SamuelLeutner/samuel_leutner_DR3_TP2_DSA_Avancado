class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def _get_node(self, prefix: str) -> TrieNode:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def starts_with(self, prefix: str) -> bool:
        return self._get_node(prefix) is not None

    def _collect_words(self, node: TrieNode, current_prefix: str) -> list:
        words = []
        if node.is_end:
            words.append(current_prefix)
        for char in sorted(node.children.keys()):
            words.extend(
                self._collect_words(node.children[char], current_prefix + char)
            )
        return words

    def autocomplete(self, prefix: str, k: int) -> list:
        node = self._get_node(prefix)
        if not node:
            return []
        return self._collect_words(node, prefix)[:k]

    def autocorrect(self, word: str) -> str:
        if self.search(word):
            return word
        node = self.root
        shared_prefix = ""
        for char in word:
            if char in node.children:
                shared_prefix += char
                node = node.children[char]
            else:
                break
        candidates = self._collect_words(node, shared_prefix)
        return candidates[0] if candidates else ""
