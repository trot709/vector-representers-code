# generate_plots.py
# Tokenizes texts using different tiktoken models and generates bar graphs

import tiktoken
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import string
import os
from text import texts

# Define the tokenization models to use
# Using three different encodings from tiktoken
models = {
    "p50k_base": tiktoken.get_encoding("p50k_base"),      # Used by GPT-3.5
    "cl100k_base": tiktoken.get_encoding("cl100k_base"),  # Used by GPT-4
    "o200k_base": tiktoken.get_encoding("o200k_base")       # Used by later GPT models
}

# Function to count words and punctuation marks
def count_words_punctuation(text):
    """
    Counts the total number of words plus punctuation marks in the text.
    Words are split by whitespace, and punctuation is counted separately.
    """
    words = text.split()
    punctuation_count = sum(1 for char in text if char in string.punctuation)
    return len(words) + punctuation_count

# Initialize dictionaries to store results
results = {}

# Process each text with each tokenization model
for model_name, encoding in models.items():
    print("retreieving data for", model_name)
    results[model_name] = {
        "text_names": [],
        "token_counts": [],
        "word_punct_counts": []
    }
    
    for text_name, text_data in texts.items():
        content = text_data["content"]
        
        # Tokenize the text
        tokens = encoding.encode(content)
        token_count = len(tokens)
        
        # Count words + punctuation
        word_punct_count = count_words_punctuation(content)
        
        # Store results
        results[model_name]["text_names"].append(text_name)
        results[model_name]["token_counts"].append(token_count)
        results[model_name]["word_punct_counts"].append(word_punct_count)
        
        # Print counts for verification
        print(f"{model_name} - {text_name}:")
        print(f"  Tokens: {token_count}")
        print(f"  Words + Punctuation: {word_punct_count}")
        print()

# Create plots directory if it doesn't exist
plots_dir = "plots"
if not os.path.exists(plots_dir):
    os.makedirs(plots_dir)
    print(f"Created directory: {plots_dir}")

# Generate bar plots for each tokenization model using seaborn
sns.set_style("whitegrid")

for model_name in models.keys():
    text_names = results[model_name]["text_names"]
    token_counts = results[model_name]["token_counts"]
    word_punct_counts = results[model_name]["word_punct_counts"]
    
    # Create a DataFrame for seaborn
    plot_data = []
    for i, text_name in enumerate(text_names):
        plot_data.append({"Text": text_name, "Count": token_counts[i], "Type": "Tokens"})
        plot_data.append({"Text": text_name, "Count": word_punct_counts[i], "Type": "Words + Punctuation"})
    
    df = pd.DataFrame(plot_data)
    
    # Create the plot using seaborn
    plt.figure(figsize=(12, 7))
    ax = sns.barplot(data=df, x="Text", y="Count", hue="Type", 
                     palette=["steelblue", "coral"], alpha=0.8)
    
    # Add value labels on bars
    for container in ax.containers:
        ax.bar_label(container, fmt='%d', fontsize=8)
    
    plt.xlabel('Text Source', fontsize=12, fontweight='bold')
    plt.ylabel('Count', fontsize=12, fontweight='bold')
    plt.title(f'Tokenization Comparison using {model_name}', 
              fontsize=14, fontweight='bold', pad=20)
    plt.xticks(rotation=45, ha='right')
    plt.legend(fontsize=10, title='Count Type')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    # Save the plot to plots directory
    filename = os.path.join(plots_dir, f'{model_name}_tokenization_counts.png')
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Saved plot: {filename}")
    plt.close()

# Create a combined plot with all 3 tokenization models
print("\nCreating combined plot...")
fig, axes = plt.subplots(3, 1, figsize=(14, 18))
fig.suptitle('Tokenization Comparison - All Models', fontsize=16, fontweight='bold', y=0.995)

# Use explicit order for combined plot: p50k_base, cl100k_base, o200k_base
model_order = ["p50k_base", "cl100k_base", "o200k_base"]
for idx, model_name in enumerate(model_order):
    text_names = results[model_name]["text_names"]
    token_counts = results[model_name]["token_counts"]
    word_punct_counts = results[model_name]["word_punct_counts"]
    
    # Create a DataFrame for seaborn
    plot_data = []
    for i, text_name in enumerate(text_names):
        plot_data.append({"Text": text_name, "Count": token_counts[i], "Type": "Tokens"})
        plot_data.append({"Text": text_name, "Count": word_punct_counts[i], "Type": "Words + Punctuation"})
    
    df = pd.DataFrame(plot_data)
    
    # Create the plot using seaborn on the subplot
    ax = axes[idx]
    sns.barplot(data=df, x="Text", y="Count", hue="Type", 
                palette=["steelblue", "coral"], alpha=0.8, ax=ax)
    
    # Add value labels on bars
    for container in ax.containers:
        ax.bar_label(container, fmt='%d', fontsize=7)
    
    ax.set_xlabel('Text Source', fontsize=11, fontweight='bold')
    ax.set_ylabel('Count', fontsize=11, fontweight='bold')
    ax.set_title(f'{model_name}', fontsize=12, fontweight='bold', pad=15)
    ax.tick_params(axis='x', rotation=45)
    ax.legend(fontsize=9, title='Count Type')
    ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
combined_filename = os.path.join(plots_dir, 'all_models_tokenization_counts.png')
plt.savefig(combined_filename, dpi=300, bbox_inches='tight')
print(f"Saved combined plot: {combined_filename}")
plt.close()

print("\nAll plots have been generated and saved to the 'plots' directory!")

