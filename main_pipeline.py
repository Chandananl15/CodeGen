import sys
import preprocess_pipeline, semantic_pipeline, pipeline_pe, encoder_pipeline, decoder_pipeline, postprocess_pipeline, evoluation_pipeline

def main():
    print("=== Multi-Language Code Translation Pipeline ===")

    # 1. Input from user
    code = input("Enter your source code:\n")
    target_lang = input("Enter target language (python/java/c/cpp): ").lower()

    # 2. Preprocessing
    lang, cleaned_code = preprocess_pipeline.run(code)
    print(f"\n[Preprocessing] Detected language: {lang}")

    # 3. Parsing
    parsed = parser.run(lang, cleaned_code)
    print("[Parsing] Parsed structure generated.")

    # 4. IR conversion
    ir_code = ir.run(parsed)
    print("[IR] Intermediate Representation created.")

    # 5. Semantic preservation
    semantic_emb = semantic_pipeline.run(ir_code, cleaned_code)
    print("[Semantic] Embedding + checks done.")

    # 6. Decoder
    target_code = decoder_pipeline.run(semantic_emb, target_lang)
    print(f"[Decoder] Code generated in {target_lang}.")

    # 7. Postprocessing
    final_code = postprocess_pipeline.run(target_code, target_lang)
    print("[Postprocessing] Final formatted code ready.\n")

    # Show translated code
    print("=== Translated Code ===")
    print(final_code)

    # 8. Validation & Testing
    validation_pipeline.run(final_code, target_lang, cleaned_code, lang)

if __name__ == "__main__":
    main()
