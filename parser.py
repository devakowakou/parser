import nltk
import sys

TERMINALS = """
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself"
N -> "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she"
N -> "smile" | "thursday" | "walk" | "we" | "word"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat"
V -> "smiled" | "tell" | "were"
"""

NONTERMINALS = """
S -> NP VP | VP | S Conj S

NP -> N | Det N | Det Adj N | NP PP | NP Conj NP
VP -> V | V NP | V PP | Adv VP | VP Adv
PP -> P NP
"""

grammar = nltk.CFG.fromstring(NONTERMINALS + TERMINALS)
parser = nltk.ChartParser(grammar)


def main():
    # If filename specified, read sentence from file
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            s = f.read()

    # Otherwise, get sentence as input
    else:
        s = input("Sentence: ")

    # Convert input into list of words
    s = preprocess(s)

    # Attempt to parse sentence
    try:
        trees = list(parser.parse(s))
    except ValueError as e:
        print(e)
        return
    if not trees:
        print("Could not parse sentence.")
        return

    # Print each tree with noun phrase chunks
    for tree in trees:
        tree.pretty_print()

        print("Noun Phrase Chunks")
        for np in np_chunk(tree):
            print(" ".join(np.flatten()))


def preprocess(sentence):
    """
    Convert `sentence` to a list of its words.
    Pre-process sentence by converting all characters to lowercase
    and removing any word that does not contain at least one alphabetic
    character.
    """
    # Tokenisation simple (alternative si nltk.tokenize pose problème)
    words = sentence.split()
    
    # Filter and process words
    processed_words = []
    for word in words:
        # Remove punctuation and convert to lowercase
        word_clean = ''.join(char for char in word if char.isalnum()).lower()
        # Keep only words that contain at least one alphabetic character
        if word_clean and any(char.isalpha() for char in word_clean):
            processed_words.append(word_clean)
    
    return processed_words


def np_chunk(tree):
    chunks = []
    
    print("=== All NP subtrees ===")
    for subtree in tree.subtrees():
        if subtree.label() == "NP":
            has_np_descendant = False
            for descendant in subtree.subtrees():
                if descendant != subtree and descendant.label() == "NP":
                    has_np_descendant = True
                    break
            
            status = "CHUNK" if not has_np_descendant else "SKIP (has NP descendant)"
            print(f"{status}: {subtree}")
            
            if not has_np_descendant:
                chunks.append(subtree)
    
    print("=== Final chunks ===")
    for chunk in chunks:
        print(f"Chunk: {chunk}")
    
    return chunks


if __name__ == "__main__":
    main()