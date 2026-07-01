# Multi-Language Code Generation with Semantic Consistency

## Project Overview

This project is a cross-language code translation system that translates programs between **Python, Java, C, and C++** while preserving their original logic and behavior.

Instead of performing simple syntax conversion, the system uses **Abstract Syntax Trees (AST)**, **Intermediate Representation (IR)**, and **semantic analysis** to understand the source program before generating equivalent code in the target language. The translated code is then validated through compilation and execution to ensure functional correctness.

---

# Problem Statement

Developers often need to migrate software between programming languages. Existing syntax-based translators may generate syntactically correct code but often fail to preserve the original program logic.

The objective of this project is to build a multilingual code translation system that maintains semantic consistency while generating readable and functionally correct code.

---

# Features

* Supports Python, Java, C, and C++ translation
* AST-based source code parsing
* Intermediate Representation (IR) generation
* Semantic and type analysis
* Code generation in target language
* Compilation and execution-based validation
* Translation accuracy evaluation
* Translation time measurement
* Execution success validation

---

# Project Workflow

1. Accept source code
2. Parse source code into AST
3. Perform semantic and type analysis
4. Generate Intermediate Representation (IR)
5. Generate equivalent target language code
6. Compile and validate translated code
7. Evaluate translation performance
8. Display translated output

---

# Project Architecture

```text
           Source Code
                │
                ▼
        Input Parsing (AST)
                │
                ▼
       Semantic Analysis
                │
                ▼
 Intermediate Representation
                │
                ▼
        Code Generation
                │
                ▼
      Validation & Testing
                │
                ▼
      Translated Source Code
```

---

# Technologies Used

### Programming Language

* Python

### Libraries

* AST
* Tree-Sitter
* NumPy
* Matplotlib
* NetworkX

### Validation Tools

* GCC
* G++
* Javac

---

# Benchmark Programs

Instead of a traditional machine learning dataset, the project uses **10+ benchmark programs** written in multiple programming languages to evaluate translation quality.

Languages include:

* Python
* Java
* C
* C++

---

# Translation Process

* Parse source code into AST
* Extract semantic information
* Generate Intermediate Representation
* Perform semantic validation
* Generate target language code
* Compile translated code
* Execute translated program
* Verify functional correctness

---

# Evaluation Metrics

| Metric               | Result                  |
| -------------------- | ----------------------- |
| Translation Accuracy | ~70%                    |
| Benchmark Programs   | 10+                     |
| Validation           | Compilation & Execution |

---

# Modules

### Input Parsing

* Parses source code
* Generates AST

### Semantic Analysis

* Type inference
* Control flow analysis
* Data flow analysis

### Code Generation

* Converts IR into target language
* Generates equivalent source code

### Validation

* Compiles translated code
* Executes translated program
* Checks functional correctness

### Evaluation

* Translation Accuracy
* Execution Success Rate
* Translation Time

---

# Results

* Developed a multilingual code translation system.
* Preserved semantic consistency using AST and IR.
* Supported Python, Java, C, and C++ translation.
* Achieved approximately **70% translation accuracy** across **10+ benchmark programs**.
* Validated translated code through compilation and execution.
* Selected for conference presentation for its contribution to automated code translation.
