"""
What each dataset is:

1. "punkt"
    Sentence and word tokenization models. Needed for splitting text into words/sentences.

2. "punkt_tab"
    Extra tokenizer tables (language-specific tokenization rules).

3. "averaged_perceptron_tagger"
    Part-of-speech (POS) tagging model (older English tagger).

4. "averaged_perceptron_tagger_eng"
    Newer English-specific POS tagger.

quiet=True means:
    It downloads silently (no download progress messages).
"""

import logging
import sys

import nltk

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)
    nltk.download("averaged_perceptron_tagger", quiet=True)
    nltk.download("averaged_perceptron_tagger_eng", quiet=True)
    logger.info("NLTK data downloaded successfully")
except Exception as e:
    logger.error("Error downloading NLTK data: %s", e)
    sys.exit(1)
