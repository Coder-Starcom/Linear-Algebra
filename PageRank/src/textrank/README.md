## 🏗️ 1. The Core Algorithm

### `textrank()`

This is the **Grand Architect** 🏰. It coordinates the entire journey from a messy paragraph to a list of ranked keywords.

1. **Filters:** Calls the cleanup crew (`__preprocess_document`). 🧹
2. **Builds the Graph:** Uses **Sliding Window** logic. If "Magic" and "Wand" appear near each other, it draws a line between them. 📏
3. **Formats:** Turns those connections into a dictionary of numbers that the PageRank math can understand. 🔢
4. **Calculates:** Hands the graph over to the PageRank engine to see which words are the "VIPs." 🏆
5. **Sorts:** Delivers a neat list from "Most Important" to "Least Important." 📈

---

## 🧪 2. Document Preprocessing

### `__preprocess_document()`

This is the **Gatekeeper** 🚪. It decides which words are "worthy" of being keywords.

- **Tokenizes:** Chops the big text into individual words. 🪓
- **POS Tagging:** Labels words as Nouns, Verbs, or Adjectives. 🏷️
- **Filters:** Keeps only the **Nouns** and **Adjectives** (by default).
- **Why:** We care about "Dragon" (Noun) and "Fiery" (Adjective), but we don't need "the," "and," or "it" taking up space! 🚫

---

## 🛠️ 3. NLP Utilities (The Helpers)

### `__tokenize_words()`

The **Word Slicer** 🍕. It uses the `nltk` library to split text correctly, making sure "don't" or "U.S.A." are handled like a pro.

### `__tag_parts_of_speech()`

The **Grammar Detective** 🕵️‍♂️. It looks at a word and says, "Aha! You're a Noun!" This is crucial because words can change meaning based on context.

### `__is_punctuation()`

The **Symbol Sifter** 🔍. It checks if a "word" is actually just a period, comma, or exclamation point and tosses them out. 🎈

### `__ascii_only()`

The **Digital Sanitizer** 🧼. It scrubs away any weird symbols or emojis that might confuse the algorithm, keeping only standard characters.

---

## 🚀 4. Execution & Testing

### `apply_text_rank()`

The **Demo Runner** 🏎️. It’s a convenient helper that:

1. Grabs a `.txt` file from your folder. 📁
2. Cleans the text. ✨
3. Runs the `textrank` logic. ⚙️
4. Prints a beautiful report of the scores so you can see the results! 📄

### `main()`

The **Master Switch** 🔌. It automatically runs the algorithm on classic fairy tales like _Cinderella_ and _Rapunzel_ to show off what it can do. 👸

---

### 📋 Summary of Data Flow

| Step | Function                | Input 📥        | Output 📤                        |
| ---- | ----------------------- | --------------- | -------------------------------- |
| 1    | `__tokenize_words`      | Raw Text 📖     | List of all words                |
| 2    | `__tag_parts_of_speech` | List of words   | List of POS tags                 |
| 3    | `__preprocess_document` | Raw Text 📖     | List of "Clean" Nouns/Adjectives |
| 4    | `textrank`              | Clean Word List | Final Keyword Rankings 👑        |
