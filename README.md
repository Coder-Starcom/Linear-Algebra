## 🕸️ 1. PageRank & TextRank: The Logic of Influence

**PageRank** is the algorithm that built the modern web. It treats the internet as a giant graph where "importance" is a fluid that flows between nodes via links. 🌊

- **The Concept:** A page is important if important pages point to it.
- **TextRank:** This applies the same logic to **Language**. By treating words as nodes and their proximity as links, we can identify the "keywords" that hold a document together. 💎

---

## 📉 2. SVD Image Decompression: The Power of Approximation

**Singular Value Decomposition (SVD)** is a mathematical "super-tool" used to compress images by stripping away redundant data. 🖼️

- **Energy & Storage:** SVD breaks an image into its most significant "signals." By keeping only the top k singular values (the "Energy"), we can discard up to 90% of the data (the "Storage") while keeping the image recognizable. 🔋
- **The Norm:** We use the **Frobenius Norm** to measure the "Error" or distance between the original high-resolution image and our compressed version. 📏
- **Trade-off:** High compression = Lower storage but higher error. ⚖️
