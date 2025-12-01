# decoder_pipeline.py
# Industrial version with auto language detection

import re
from preprocess_pipeline import Preprocessor
from encoder_pipeline import Encoder
from semantic_pipeline import SemanticPreserver

class CodeDecoder:
    def __init__(self):
        pass

    def decode(self, embedding, target_lang="python"):
        if target_lang == "python":
            return self._decode_python(embedding)
        elif target_lang == "java":
            return self._decode_java(embedding)
        elif target_lang == "cpp":
            return self._decode_cpp(embedding)
        elif target_lang == "c":
            return self._decode_c(embedding)
        else:
            raise ValueError(f"Unsupported target language: {target_lang}")

    def _decode_python(self, embedding):
        return f"def {embedding['function']}({', '.join(embedding['params'])}):\n    {embedding['body']}"

    def _decode_java(self, embedding):
        return f"""public class Example {{
    public static int {embedding['function']}(int {embedding['params'][0]}, int {embedding['params'][1]}) {{
        {embedding['body']};
    }}
}}"""

    def _decode_cpp(self, embedding):
        return f"""#include <iostream>
using namespace std;

int {embedding['function']}(int {embedding['params'][0]}, int {embedding['params'][1]}) {{
    {embedding['body']};
}}"""

    def _decode_c(self, embedding):
        return f"""#include <stdio.h>

int {embedding['function']}(int {embedding['params'][0]}, int {embedding['params'][1]}) {{
    {embedding['body']};
}}"""


def detect_language(code_str):
    """Simple regex-based language detection"""
    if "def " in code_str:
        return "python"
    elif "public class" in code_str or code_str.strip().endswith(";"):
        return "java"
    elif "#include" in code_str and "using namespace std" in code_str:
        return "cpp"
    elif "#include" in code_str and "stdio.h" in code_str:
        return "c"
    else:
        return "unknown"


if __name__ == "__main__":
    # Step 1: Input from user
    print("Paste your source code (Python/Java/C/C++). End with Enter:")
    source_code = ""
    while True:
        try:
            line = input()
            if line.strip() == "":
                break
            source_code += line + "\n"
        except EOFError:
            break

    # Step 2: Detect language
    detected_lang = detect_language(source_code)
    print(f"\n[INFO] Detected source language: {detected_lang}")

    # Step 3: Preprocess
    preprocessor = Preprocessor()
    preprocessed = preprocessor.run(source_code)

    # Step 4: Encode
    encoder = Encoder()
    embedding = encoder.encode(preprocessed)

    # Step 5: Semantic Preservation
    semantic = SemanticPreserver()
    preserved_embedding = semantic.enforce(embedding)

    # Step 6: Decode
    decoder = CodeDecoder()

    print("\n=== Final Translated Code ===")
    for lang in ["python", "java", "cpp", "c"]:
        if lang != detected_lang:  # don’t re-generate same source lang
            print(f"\n--- {lang.upper()} ---")
            print(decoder.decode(preserved_embedding, lang))
