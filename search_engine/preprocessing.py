import re

common = {"a", "an", "the", "and", "or", "but", "if", "of", "to", "in", "on",
    "at", "by", "for", "with", "from", "as", "into", "about",
    "is", "are", "was", "were", "be", "been", "being", "am",
    "do", "does", "did", "has", "have", "had",
    "this", "that", "these", "those", "it", "its",
    "i", "you", "he", "she", "we", "they", "them", "their",
    "what", "which", "who", "how", "when", "where", "why",
    "can", "will", "would", "should", "could",
    "so", "than", "then", "there", "here", "also", "very"}

def tokenize(a):
    words = re.findall(r"[a-z0-9]+", a.lower())
    return [w for w in words if w not in common]