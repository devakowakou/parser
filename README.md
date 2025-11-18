# 📝 Projet Parser - Analyseur Syntaxique

## 🎯 Description du Projet

Ce projet implémente un **analyseur syntaxique** (parser) en Python utilisant la bibliothèque NLTK. L'objectif est d'analyser des phrases anglaises et d'en extraire les groupes nominaux (noun phrases) selon une grammaire contextuelle définie.

## 🚀 Fonctionnalités

- **Tokenisation et prétraitement** des phrases
- **Analyse syntaxique** selon une grammaire context-free
- **Extraction des groupes nominaux** (noun phrase chunks)
- **Visualisation des arbres syntaxiques**

## 📁 Structure du Projet

```
.
├── parser.py
├── README.md
├── requirements.txt
└── sentences
    ├── 10.txt
    ├── 1.txt
    ├── 2.txt
    ├── 3.txt
    ├── 4.txt
    ├── 5.txt
    ├── 6.txt
    ├── 7.txt
    ├── 8.txt
    └── 9.txt
```

## 🛠️ Installation et Configuration

1. **Cloner le projet** :
   ```bash
   git clone https:github.com/devakowakou/parser
   cd parser
   ```

2. **Créer un environnement virtuel** (recommandé) :
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Sur Windows: .venv\Scripts\activate
   ```

3. **Installer les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

4. **Télécharger les données NLTK** :
   ```python
   python -c "import nltk; nltk.download('punkt_tab')"
   ```

## 💻 Utilisation

### Analyser une phrase saisie manuellement :
```bash
python parser.py
# Entrez une phrase quand invité, par exemple : "Holmes sat."
```

### Analyser une phrase depuis un fichier :
```bash
python parser.py sentences/1.txt
```

### Exemple de sortie :
```
        S     
   _____|___   
  NP        VP
  |         |  
  N         V 
  |         |  
holmes     sat

Noun Phrase Chunks
holmes
```

## 📊 Grammaire Implémentée

### Symboles Terminaux (TERMINALS)
- **N** : Noms (holmes, companion, day...)
- **V** : Verbes (arrived, came, chuckled...)
- **Det** : Déterminants (a, an, his, the...)
- **Adj** : Adjectifs (country, dreadful, little...)
- **Adv** : Adverbes (down, here, never...)
- **P** : Prépositions (at, before, in, of...)
- **Conj** : Conjonctions (and, until)

### Symboles Non-Terminaux (NONTERMINALS)
```
S -> NP VP | VP | S Conj S
NP -> N | Det N | Det Adj N | NP PP | NP Conj NP
VP -> V | V NP | V PP | Adv VP | VP Adv
PP -> P NP
```

## 🔧 Fonctions Clés

### `preprocess(sentence)`
- Tokenise la phrase en mots
- Convertit en minuscules
- Filtre les tokens sans caractères alphabétiques

### `np_chunk(tree)`
- Extrait tous les groupes nominaux d'un arbre syntaxique
- Un "chunk" NP est défini comme un sous-arbre étiqueté NP qui ne contient pas d'autres NP

## ✅ Tests et Validation

### Tests automatisés :
```bash
check50 ai50/projects/2024/x/parser
```

### Vérification du style :
```bash
style50 parser.py
```

## 📝 Exemples de Phrases Supportées

- "Holmes sat."
- "I arrived."
- "We arrived the day before Thursday."
- "His little country home."
- "She never said anything."
- "Holmes sat in the red armchair and he chuckled."

## 🎓 Concepts Linguistiques Appliqués

- **Grammaire context-free** (CFG)
- **Analyse syntaxique** (parsing)
- **Groupes nominaux** (noun phrases)
- **Arbres syntaxiques**
- **Relations syntaxiques** (sujet-verbe, déterminant-nom, etc.)

## 🤝 Contribution

Ce projet a été développé dans le cadre du cours d'Intelligence Artificielle de l'Académie des Mathématiques Appliquées.

## 📄 Licence

Projet éducatif - CS50 AI 2024

---

**Auteur**: devakowakou  
**Date**: 2025
**Enseignant**: Lucien TITO  
**Institution**: Académie des Mathématiques Appliquées