# Vector Representers Code

This repository contains a preliminary paper that analyzes the carriers of meaning in Large Language Models, as well as code to tokenize various text sources using different tokenization models from the `tiktoken` library and visualize the results using `seaborn`.

The majority of code in this repository was created using Cursor AI assisted programming

## Overview

The project tokenizes six different text sources:
1. First 2 paragraphs of Moby Dick by Herman Melville
2. 10 random Twitter exchanges (simulated)
3. First 5 verses of Genesis from the King James Bible
4. An excerpt from The Odyssey by Homer
5. An excerpt from Einstein's paper "On the Electrodynamics of Moving Bodies"
6. Sections 2.15-2.16 from Wittgenstein's Tractatus Logico-Philosophicus

Each text is tokenized using three different tokenization models:
- `cl100k_base` (used by GPT-4)
- `p50k_base` (used by GPT-3.5)
- `r50k_base` (used by GPT-2)

For each text, the code counts:
- Total number of tokens
- Total number of words + punctuation marks

The results are visualized in bar graphs, one for each tokenization model.

## Requirements

- Python 3.7 or higher
- `tiktoken` library
- `matplotlib` library
- `seaborn` library

## Installation

1. **Clone or download this repository**

2. **Install the required Python packages**:

   ```bash
   pip install tiktoken matplotlib seaborn
   ```

   Or if you prefer to use a requirements file:

   ```bash
   pip install -r requirements.txt
   ```

   (Note: If `requirements.txt` doesn't exist, you can create it with the package names listed above)

## Usage

1. **Ensure both `text.py` and `generate_plots.py` are in the same directory**

2. **Run the visualization script**:

   ```bash
   python generate_plots.py
   ```

3. **The script will**:
   - Tokenize each text using all three models
   - Print token counts and word + punctuation counts to the console
   - Generate three bar graph images (one for each tokenization model)
   - Save the plots as PNG files in the current directory

## Output Files

After running the script, you will find three PNG files in the directory:

- `cl100k_base_tokenization_counts.png`
- `p50k_base_tokenization_counts.png`
- `r50k_base_tokenization_counts.png`

Each graph shows:
- A comparison of token counts vs. words + punctuation counts
- All six text sources side by side
- Value labels on each bar for easy reading

## File Structure

```
vector-representers-code/
├── README.md           # This file
├── text.py            # Contains all text strings with citations
└── generate_plots.py  # Main script that tokenizes and generates plots
```

## Text Sources and Citations

All text sources and their citations are included in `text.py`. The texts are sourced from:
- Public domain works (Project Gutenberg)
- Public domain translations
- Simulated social media exchanges (for illustrative purposes)

## Notes

- The tokenization models used are standard encodings from the `tiktoken` library
- Word + punctuation counts are calculated by splitting on whitespace for words and counting all punctuation characters separately
- The plots are saved at 300 DPI for high-quality output
- If you need to modify the texts, edit the `texts` dictionary in `text.py`

## Troubleshooting

If you encounter any issues:

1. **Import errors**: Make sure all required packages are installed
   ```bash
   pip install tiktoken matplotlib seaborn
   ```

2. **File not found errors**: Ensure `text.py` is in the same directory as `generate_plots.py`

3. **Encoding errors**: The tiktoken library should handle all standard text encodings automatically

## License

This code is provided as-is for educational and research purposes. The text excerpts are from public domain sources or are simulated examples.
