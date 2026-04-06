import pandas as pd
import numpy as np

# Dataset of code patterns
data = [
    "for i in range(n):",
    "if x > 0:",
    "def function_name(params):",
    "df.head()",
    "df.describe()",
    "np.array([])",
    "np.mean(arr)",
    "plt.plot(x, y)",
    "plt.show()",
    "while True:"
]

df = pd.DataFrame(data, columns=["code"])

def similarity_score(input_text, pattern):
    input_words = set(input_text.lower().split())
    pattern_words = set(pattern.lower().split())

    # Jaccard similarity
    intersection = len(input_words & pattern_words)
    union = len(input_words | pattern_words)

    return intersection / union if union != 0 else 0

def suggest_code(user_input, language="Python", top_k=3):
    scores = []

    for pattern in df["code"]:
        score = similarity_score(user_input, pattern)
        scores.append(score)

    scores = np.array(scores)

    # Get top K matches
    top_indices = scores.argsort()[-top_k:][::-1]

    return df.iloc[top_indices]["code"].tolist()