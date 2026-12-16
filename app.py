"""Local AASTU prototype. Run from any directory; answers are not official advice."""
from pathlib import Path
import pandas as pd
import numpy as np
import re
import unicodedata
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from amseg.amharicNormalizer import AmharicNormalizer
ROOT = Path(__file__).resolve().parent
kb = pd.read_csv(ROOT / "data/knowledge_base.csv")
import re
import unicodedata

def preprocess_text(text):
    text = str(text)
    text = unicodedata.normalize("NFC", text)
    text = text.casefold()
    text = re.sub(r"[^\w\s]|_", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text

print("Baseline preprocessing function created successfully!")

romanized_variants = {
    "mezgeba": [
        "mezgeba", "mezgba", "mizgeba",
        "mizgba", "mzgba", "mzgb"
    ],

    "new": [
        "new", "nw", "naw"
    ],

    "meche": [
        "meche", "mche", "miche", "mch"
    ],

    "min": [
        "min", "mn", "men"
    ],

    "fetena": [
        "fetena", "ftna", "fitena",
        "fetna", "ftn"
    ],

    "endet": [
        "endet", "indet", "ndet",
        "endiet", "endt"
    ],

    "yet": [
        "yet", "yt", "yit"
    ],

    "sint": [
        "sint", "snt", "sent"
    ],

    "timhirt": [
        "timhirt", "temhirt", "tmhrt",
        "timirt", "tmrt"
    ],

    "yichalal": [
        "yichalal", "ychalal",
        "ychlal", "yichlal"
    ],

    "wedet": [
        "wedet", "wdt", "wedit"
    ],

    "alebet": [
        "alebet", "albt", "alebt"
    ]
}

# Reverse mapping for faster lookup

variant_map = {
    variant: standard
    for standard, variants in romanized_variants.items()
    for variant in variants
}

print("Total spelling variations:", len(variant_map))

import re
import unicodedata

def advanced_preprocess(text):

    text = unicodedata.normalize("NFC", str(text))

    # Normalize Ethiopic words using amseg
    text = re.sub(
        r"[\u1200-\u135A]+",
        lambda m: AmharicNormalizer.normalize(m.group()),
        text
    )

    # Lowercase Latin letters
    text = text.casefold()

    # Remove punctuation and extra spaces
    text = re.sub(r"[^\w\s]|_", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    tokens = text.split()

    # Detect likely Romanized Amharic context
    markers = {
        "mezgeba", "mezgba", "mizgeba", "mizgba",
        "mzgba", "mzgb", "meche", "mche", "miche",
        "mch", "fetena", "fitena", "ftna",
        "endet", "indet", "ndet", "nw",
        "timhirt", "tmhrt", "yichalal"
    }

    romanized_context = any(
        token in markers for token in tokens
    )

    # Normalize known spelling variations
    if romanized_context:
        tokens = [
            variant_map.get(token, token)
            for token in tokens
        ]

    return " ".join(tokens)

def consonant_skeleton(text):

    text = advanced_preprocess(text)

    # Remove vowels from Latin words only
    # Preserve Amharic Fidel and numbers

    def remove_vowels(match):
        word = match.group()
        skeleton = re.sub(r"[aeiou]", "", word)

        return skeleton if skeleton else word

    return re.sub(r"[a-z]+", remove_vowels, text)

def is_romanized_amharic(text):

    tokens = set(preprocess_text(text).split())

    romanized_markers = {
        "mezgeba", "mezgba", "mizgeba",
        "mizgba", "mzgba", "mzgb",
        "meche", "mche", "miche", "mch",
        "fetena", "ftna", "fitena", "fetna",
        "endet", "indet", "ndet", "endiet",
        "timhirt", "timirt", "tmhrt",
        "yichalal", "ychalal", "nw",
        "alebet", "albt"
    }

    return bool(tokens.intersection(romanized_markers))


examples = [
    "mizgba mche nw",
    "ftna meche new",
    "When is registration?",
    "I need a new student ID",
    "ምዝገባ መቼ ነው?"
]

for text in examples:
    print(text, ":", is_romanized_amharic(text))

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Model A: Baseline
baseline_vectorizer = TfidfVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 5)
)

baseline_matrix = baseline_vectorizer.fit_transform(
    kb["baseline_question"]
)

# Model B: Improved normalization
normalized_vectorizer = TfidfVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 5)
)

normalized_matrix = normalized_vectorizer.fit_transform(
    kb["normalized_question"]
)

# Additional features for Model C
skeleton_vectorizer = TfidfVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 5)
)

skeleton_matrix = skeleton_vectorizer.fit_transform(
    kb["skeleton_question"]
)

print("All vectorizers created successfully!")

print("Baseline matrix:", baseline_matrix.shape)
print("Normalized matrix:", normalized_matrix.shape)
print("Skeleton matrix:", skeleton_matrix.shape)

def calculate_similarity(question, model="hybrid"):

    if model == "baseline":

        query = preprocess_text(question)

        query_vector = baseline_vectorizer.transform(
            [query]
        )

        scores = cosine_similarity(
            query_vector, baseline_matrix
        ).flatten()

    elif model in ["improved", "hybrid"]:

        query = advanced_preprocess(question)

        query_vector = normalized_vectorizer.transform(
            [query]
        )

        normalized_scores = cosine_similarity(
            query_vector, normalized_matrix
        ).flatten()

        scores = normalized_scores

        if model == "hybrid" and is_romanized_amharic(question):

            skeleton = consonant_skeleton(question)

            skeleton_vector = skeleton_vectorizer.transform(
                [skeleton]
            )

            skeleton_scores = cosine_similarity(
                skeleton_vector, skeleton_matrix
            ).flatten()

            scores = (
                0.7 * normalized_scores +
                0.3 * skeleton_scores
            )

    else:
        raise ValueError("Unknown model")

    return scores


print("All three similarity models are ready!")

def detect_language(question):

    # Check for Ethiopic characters
    if re.search(r"[\u1200-\u137F]", question):
        return "am"

    # Check for Romanized Amharic
    if is_romanized_amharic(question):
        return "am"

    # English fallback
    return "en"


language_tests = [
    "ምዝገባ መቼ ነው?",
    "mizgba mche nw",
    "ftna meche new",
    "When is registration?",
    "Where is my dormitory?"
]

for question in language_tests:
    print(question, "->", detect_language(question))

def chatbot(question, model="hybrid",
            threshold=0.45, margin=0.05,
            language="auto"):

    # Select response language
    if language == "auto":
        language = detect_language(question)

    fallback = {
        "am": "ይቅርታ፣ ለጥያቄዎ ተስማሚ መልስ አላገኘሁም። እባክዎ ጥያቄዎን በሌላ መንገድ ይጠይቁ።",
        "en": "Sorry, I could not find a relevant answer. Please rephrase your question."
    }

    # Handle empty questions
    if not preprocess_text(question):
        return fallback[language], 0.0, "unknown"

    # Calculate similarity scores
    scores = calculate_similarity(question, model)

    # Find the best matching question
    best_index = int(np.argmax(scores))
    best_score = float(scores[best_index])

    best_match = kb.iloc[best_index]

    # Reject low-similarity questions
    if best_score < threshold:
        return fallback[language], best_score, "unknown"

    # Find the best competing intent
    other_indices = np.flatnonzero(
        kb["intent"].to_numpy() != best_match["intent"]
    )

    if len(other_indices) > 0:

        second_score = float(
            scores[other_indices].max()
        )

        # Reject ambiguous questions
        if best_score - second_score < margin:

            message = {
                "am": "እባክዎ ጥያቄዎን በተጨማሪ ያብራሩ።",
                "en": "Could you please make your question more specific?"
            }

            return message[language], best_score, "ambiguous"

    # Select the answer language
    if language == "am":
        answer = best_match["answer_am"]
    else:
        answer = best_match["answer_en"]

    return answer, best_score, best_match["intent"]

def chatbot_response(question, model="hybrid",
                     threshold=0.45, margin=0.05,
                     language="auto"):

    response_language = (
        detect_language(question)
        if language == "auto"
        else language
    )

    answer, score, intent = chatbot(
        question,
        model=model,
        threshold=threshold,
        margin=margin,
        language=response_language
    )

    if intent in ["unknown", "ambiguous"]:
        return {
            "Answer": answer,
            "Intent": intent,
            "Similarity": round(score, 4),
            "Verification": "Not applicable",
            "Source": ""
        }

    scores = calculate_similarity(question, model)
    best_match = kb.iloc[int(np.argmax(scores))]

    status = best_match["verification_status"]

    warnings = {
        "Historical_notice": {
            "am": "ማሳሰቢያ፦ ይህ የቀድሞ ማስታወቂያ ነው።",
            "en": "Note: This is historical information. Confirm current requirements."
        },

        "Referral_unverified": {
            "am": "ማስታወሻ፦ መረጃው አልተረጋገጠም።",
            "en": "Note: This information has not been verified."
        },

        "Partial": {
            "am": "ማስታወሻ፦ መረጃው በከፊል ተረጋግጧል።",
            "en": "Note: This information is only partially verified."
        }
    }

    if status in warnings:
        answer += "\n\n" + warnings[status][response_language]

    return {
        "Answer": answer,
        "Intent": intent,
        "Similarity": round(score, 4),
        "Verification": status,
        "Source": best_match["source_url"]
    }

def student_assistant(question, language):
    result = chatbot_response(question, model="improved", threshold=0.40, margin=0.05, language={"Automatic":"auto","Amharic":"am","English":"en"}[language])
    return (result["Answer"], result["Intent"], str(result["Similarity"]), result["Verification"], result["Source"])

if __name__ == "__main__":
    import gradio as gr
    demo = gr.Interface(fn=student_assistant, inputs=[gr.Textbox(label="Student question", lines=2),gr.Dropdown(["Automatic","Amharic","English"], value="Automatic", label="Response language")], outputs=[gr.Textbox(label=x) for x in ["Answer","Intent","Similarity","Verification status","Source"]], title="AASTU Student Services Chatbot", description="Academic prototype. Not an official AASTU service. Do not enter private information.", analytics_enabled=False)
    demo.launch(share=False, server_name="127.0.0.1")
