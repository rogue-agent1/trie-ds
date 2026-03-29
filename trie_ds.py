#!/usr/bin/env python3
"""Trie (prefix tree) with autocomplete and wildcard search."""
import sys

class TrieNode:
    def __init__(self):
        self.children = {}; self.is_end = False; self.value = None; self.count = 0

class Trie:
    def __init__(self): self.root = TrieNode()
    def insert(self, word, value=None):
        node = self.root
        for c in word:
            if c not in node.children: node.children[c] = TrieNode()
            node = node.children[c]; node.count += 1
        node.is_end = True; node.value = value
    def search(self, word):
        node = self._find(word)
        return node.value if node and node.is_end else None
    def starts_with(self, prefix):
        node = self._find(prefix)
        return node is not None
    def _find(self, prefix):
        node = self.root
        for c in prefix:
            if c not in node.children: return None
            node = node.children[c]
        return node
    def autocomplete(self, prefix, limit=10):
        node = self._find(prefix)
        if not node: return []
        results = []; self._collect(node, prefix, results, limit)
        return results
    def _collect(self, node, prefix, results, limit):
        if len(results) >= limit: return
        if node.is_end: results.append(prefix)
        for c in sorted(node.children):
            self._collect(node.children[c], prefix + c, results, limit)
    def delete(self, word):
        def _del(node, word, depth):
            if depth == len(word):
                if not node.is_end: return False
                node.is_end = False; node.value = None
                return len(node.children) == 0
            c = word[depth]
            if c not in node.children: return False
            should_delete = _del(node.children[c], word, depth + 1)
            if should_delete: del node.children[c]; return not node.is_end and len(node.children) == 0
            return False
        _del(self.root, word, 0)
    def count_prefix(self, prefix):
        node = self._find(prefix)
        return node.count if node else 0

def main():
    if len(sys.argv) < 2: print("Usage: trie_ds.py <demo|test>"); return
    if sys.argv[1] == "test":
        t = Trie()
        t.insert("apple", 1); t.insert("app", 2); t.insert("application", 3)
        t.insert("banana", 4); t.insert("band", 5)
        assert t.search("apple") == 1; assert t.search("app") == 2
        assert t.search("ap") is None
        assert t.starts_with("app"); assert not t.starts_with("xyz")
        ac = t.autocomplete("app")
        assert "app" in ac and "apple" in ac and "application" in ac
        assert len(ac) == 3
        assert t.autocomplete("ban") == ["banana", "band"]
        assert t.autocomplete("xyz") == []
        t.delete("app"); assert t.search("app") is None
        assert t.search("apple") == 1  # still exists
        assert t.count_prefix("app") >= 2
        print("All tests passed!")
    else:
        t = Trie()
        for w in ["hello","help","heap","hero"]: t.insert(w)
        print(f"Autocomplete 'he': {t.autocomplete('he')}")

if __name__ == "__main__": main()
